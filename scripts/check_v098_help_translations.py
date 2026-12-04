#!/usr/bin/env python3
"""Independent help regression: approved paragraphs + Android lookup semantics.

No imports from existing release checkers. This models string lookup/locale choice,
not an Android UI test. Source: phyphox-android 44a4261d5e877d8c8f97c794fc3c0cbfb2cc8fd1,
PhyphoxFile.translate/getText/translationBlockParser and Helper.getLanguageRating.
"""
from pathlib import Path
from copy import deepcopy
import argparse
import re
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent.parent
COUNTS = (27, 18, 22, 22)  # Approved request, sections 2 through 5.
SHARED_HEADINGS = {'Beschleunigung', 'Winkelgeschwindigkeit', 'Magnetfeld',
                   'Temperatursonde', 'Interne Temperatur', 'Luftdruck',
                   'Relative Luftfeuchtigkeit', 'Hitzeindex', 'Beleuchtungsstärke'}


def java_trim(value):
    """java.lang.String.trim removes only edge codepoints U+0000..U+0020."""
    return value.strip(''.join(chr(i) for i in range(33)))


def english_words(value):
    """Remove only the permitted spacing prefix, never alter wording/inner whitespace."""
    value = java_trim(value)
    return value[2:] if value.startswith('\u00a0\n') else value


def restore_help_newlines(root):
    """Validate the nine scoped spacer replacements, then restore reference layout.

    Used only for structural comparisons; malformed/extra spacers are not ignored.
    """
    for view in root.findall('./views/view'):
        children = list(view)
        for i, node in enumerate(children):
            if node.tag != 'separator' or not node.get('visibility','').startswith('help_view_'):
                continue
            # Four legacy Status spacers also exist in the unchanged DE reference.
            if node.attrib=={'height':'0.7','visibility':'help_view_4'}:
                continue
            assert node.attrib == {'height':'1', 'visibility':node.get('visibility')}
            assert len(node)==0 and not (node.text or '').strip()
            assert i+1 < len(children)
            following = children[i+1]
            assert following.tag=='info' and following.get('label') in SHARED_HEADINGS
            assert following.get('visibility')==node.get('visibility')
            following.set('label','\n'+following.get('label'))
            view.remove(node)
    return root


def approved_pairs(request):
    sections = re.split(r'^## ([2-6])\. .*$', request, flags=re.M)
    content = {int(sections[i]): sections[i+1] for i in range(1,len(sections),2)}
    result = []
    for tab in range(2,6):
        parts = re.split(r'^### (?:Ausklappbare Anleitung|Hilfe) – (Deutsch|Englisch)\s*$',content[tab],flags=re.M)
        languages = {parts[i]: parts[i+1].split('###',1)[0].strip() for i in range(1,len(parts),2)}
        paragraphs = []
        for language in ('Deutsch','Englisch'):
            items=[]
            for p in re.split(r'\n\s*\n', languages[language]):
                # Remove Markdown heading markers only; keep all internal characters.
                if p.startswith('**') and p.endswith('**'):p=p[2:-2]
                items.append(p)
            paragraphs.append(items)
        assert len(paragraphs[0])==len(paragraphs[1])==COUNTS[tab-2],tab
        result.append(list(zip(*paragraphs)))
    return result


def language_rating(language, resource_locale):
    """Relevant en/de branch of Helper's algorithm, including region/fallback."""
    p=re.split('[-_]',language.lower());r=re.split('[-_]',resource_locale.lower())
    return (100 if p[0]==r[0] else 0)+(20 if (p[-1] if len(p)>1 else '')==(r[-1] if len(r)>1 else '') else 0)+(2 if p[0]=='en' else 0)


def selected_block(root, locale):
    best=language_rating(root.get('locale','en'),locale);selected=None
    for block in root.findall('./translations/translation'):
        rating=language_rating(block.get('locale'),locale)
        if rating>best:best=rating;selected=block
    return selected


def check(root, request):
    assert root.get('locale')=='de'
    en_blocks=root.findall("./translations/translation[@locale='en']")
    assert len(en_blocks)==1
    assert list(root).index(root.find('translations'))<list(root).index(root.find('views'))
    strings=en_blocks[0].findall('string')
    keys=[s.get('original') for s in strings]
    assert len(keys)==len(set(keys)), 'Duplicate original keys'
    raw=dict(zip(keys,[s.text for s in strings]))
    runtime={key:java_trim(value or '') for key,value in raw.items()}
    for locale in ('en','en-US','en-GB'):
        assert selected_block(root,locale) is en_blocks[0],locale
    for locale in ('de','de-AT','de-DE'):
        assert selected_block(root,locale) is None,locale
    expected=approved_pairs(request)
    # Read the unchanged German experiment as the spacing reference independently.
    reference=ET.parse(BASE/'docs/experiments/Voyager2_v098_DE.phyphox').getroot()
    views=root.findall('./views/view');assert len(views)==4
    all_help=root.findall('./views/view/info')
    all_help=[n for n in all_help if n.get('visibility','').startswith('help_view_')]
    assert len(all_help)==sum(COUNTS)
    shared_uses=0
    protected_uses=0
    for index,(view,pairs) in enumerate(zip(views,expected),1):
        nodes=[n for n in view.findall('info') if n.get('visibility')==f'help_view_{index}']
        refs=reference.findall('./views/view')[index-1].findall('info')
        refs=[n for n in refs if n.get('visibility')==f'help_view_{index}']
        assert len(nodes)==len(pairs)==COUNTS[index-1],index
        assert len(refs)==len(nodes)
        assert len([n for n in view.findall('toggle') if n.findtext('output')==f'help_view_{index}'])==1
        for number,(node,ref,(de,en)) in enumerate(zip(nodes,refs,pairs),1):
            label=node.get('label');key=java_trim(label)
            where=f'tab {index}, paragraph {number}'
            ref_label=ref.get('label')
            assert ref_label=='\n'+de, (where,'Reference text/spacing changed')
            gap=len(ref_label)-len(ref_label.lstrip('\n'))
            assert gap==1
            children=list(view);position=children.index(node)
            previous=children[position-1] if position else None
            spacer=previous is not None and previous.tag=='separator' and previous.get('visibility')==f'help_view_{index}'
            if key in SHARED_HEADINGS:
                shared_uses+=1
                assert label==de and spacer,(where,'Missing shared-heading spacer')
                assert previous.attrib=={'height':str(gap),'visibility':f'help_view_{index}'}
                assert runtime[key]==en,(where,'Shared translation acquired spacing')
            else:
                protected_uses+=1
                assert label==ref_label and not spacer,(where,'Extra German spacing')
                assert runtime.get(key)=='\u00a0'+'\n'*gap+en,(where,'Spacing lost after Java trim',repr(runtime.get(key)))
            assert key==de, (where,'Unexpected leading/trailing characters',repr(key))
            assert key in runtime, (where,'Android lookup misses',repr(label),repr(key))
            assert english_words(raw[key])==en, (where,'English text differs',repr(raw[key]),repr(en))
            # A matching map entry must be used; fallback to German is never accepted.
            assert english_words(runtime.get(key,label))==en, (where,'Runtime translation differs')
    assert shared_uses==9 and protected_uses==80
    separators=[n for n in root.findall('./views/view/separator') if n.get('visibility','').startswith('help_view_')]
    assert len(separators)==13
    assert sum(n.attrib=={'height':'0.7','visibility':'help_view_4'} for n in separators)==4
    restore_help_newlines(deepcopy(root))
    # Non-help elements sharing these translations must retain zero leading gaps.
    for node in list(root.find('views').iter())+list(root.find('export').iter()):
        if node.tag=='info' and node.get('visibility','').startswith('help_view_'):
            continue
        for attr in ('label','labelX','labelY','name'):
            label=node.get(attr)
            if label and not label.startswith('\n'):
                translated=runtime.get(java_trim(label),label)
                assert not translated.startswith(('\u00a0','\n','\r',' ')),(node.tag,attr,'Unwanted extra spacing')
    return sum(COUNTS)


def mutation_checks(root,request):
    # Demonstrate rejection of the original bug, missing entries, wrong punctuation,
    # internal whitespace changes, locale mistakes, duplicate keys and missing help.
    for mutation in ('newline-key','missing','punctuation','internal-space','locale','duplicate','missing-info',
                     'missing-nbsp','missing-linebreak','extra-linebreak','shared-spacing',
                     'missing-spacer','spacer-height','spacer-visibility'):
        r=deepcopy(root);block=r.find("./translations/translation[@locale='en']")
        info=r.find("./views/view/info[@visibility='help_view_1']")
        key=java_trim(info.get('label'));s=next(n for n in block.findall('string') if n.get('original')==key)
        if mutation=='newline-key':s.set('original','\n'+key)
        if mutation=='missing':block.remove(s)
        if mutation=='punctuation':s.text+='!'
        if mutation=='internal-space':info.set('label',info.get('label').replace('MESSANLEITUNG','MESS ANLEITUNG'))
        if mutation=='locale':block.set('locale','de')
        if mutation=='duplicate':block.append(deepcopy(s))
        if mutation=='missing-info':r.find('./views/view').remove(info)
        if mutation=='missing-nbsp':s.text=s.text.replace('\u00a0','',1)
        if mutation=='missing-linebreak':s.text=s.text.replace('\n','',1)
        if mutation=='extra-linebreak':s.text=s.text.replace('\u00a0\n','\u00a0\n\n',1)
        if mutation=='shared-spacing':
            shared=next(n for n in block.findall('string') if n.get('original')=='Beschleunigung')
            shared.text='\u00a0\n'+shared.text
        if mutation in ('missing-spacer','spacer-height','spacer-visibility'):
            view=r.findall('./views/view')[1];spacer=view.find('separator')
            if mutation=='missing-spacer':view.remove(spacer)
            if mutation=='spacer-height':spacer.set('height','2')
            if mutation=='spacer-visibility':spacer.set('visibility','help_view_1')
        try:check(r,request)
        except AssertionError:continue
        raise AssertionError('Regression checker accepted mutation: '+mutation)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--experiment',type=Path,default=BASE/'docs/experiments/Voyager2_v098_DE_EN.phyphox');parser.add_argument('--approved',type=Path,default=BASE/'scripts/fixtures/v098/approved_request.txt')
    args=parser.parse_args();root=ET.parse(args.experiment).getroot();request=args.approved.read_text(encoding='utf-8-sig')
    count=check(root,request);mutation_checks(root,request)
    print(f'PASS: {count} approved DE/EN help paragraphs in 4 tabs; lookup and spacing after Java trim: 80 protected prefixes + 9 scoped spacers; no gaps added to non-help labels; locale checks and 14 negative controls passed. Android optical comparison author-confirmed; permanent Pages test author-confirmed.')

if __name__=='__main__':main()
