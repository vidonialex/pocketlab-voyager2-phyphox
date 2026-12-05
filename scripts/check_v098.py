#!/usr/bin/env python3
"""Static candidate acceptance; no Android or hardware test is implied."""
from pathlib import Path
from copy import deepcopy
import argparse
import hashlib, json, re, io, zipfile, zlib
import xml.etree.ElementTree as ET
from check_release import canonical, check_experiment, main as check_frozen
from check_release import SiteLinks
from urllib.parse import urlsplit,unquote
from check_v098_help_translations import java_trim, check as check_help, mutation_checks, english_words, restore_help_newlines

BASE=Path(__file__).resolve().parent.parent
D=BASE/'docs/releases/v098'
FIXTURES=BASE/'scripts/fixtures/v098'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def technical_views(root):
    views=restore_help_newlines(deepcopy(root)).find('views')
    for view in views:
        for node in list(view):
            if node.tag=='info' and node.get('visibility','').startswith('help_view_'):
                view.remove(node)
        for node in view.iter():
            for attr in ('label','labelX','labelY'):
                node.attrib.pop(attr,None)
    return canonical(views)

def main():
    parser = argparse.ArgumentParser(description='Prüft die v0.9.8-Artefakte und ihre Referenztexte.')
    parser.add_argument(
        '--post-release-docs', action='store_true',
        help='Erlaubt redaktionell fortgeführte Dokumentation; historische Release-Hashes bleiben unverändert.'
    )
    args = parser.parse_args()
    check_frozen()
    manifest=json.loads((BASE/'release_manifest_v098.json').read_text(encoding='utf-8'))
    assert manifest['version']=='v0.9.8'
    approved_hashes={
        'docs/experiments/Voyager2_v098_DE.phyphox':'aad1d6417bfe0f2ecfd3fd6011029212d8ba2183b822565db3d10487b992e4a0',
        'docs/experiments/Voyager2_v098_DE_EN.phyphox':'8ef478ea6661fcac9cda4482a926108b73bcd94fabbd8c67f349cde7ccd14695',
    }
    assert manifest['approved_experiments']==approved_hashes
    assert manifest['hashes'] and all(manifest['hashes'][p]==v for p,v in approved_hashes.items())
    checksum_rows={line.split('  ',1)[1]:line.split('  ',1)[0] for line in (D/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()}
    expected_checksums=dict(manifest['hashes'])
    expected_checksums['release_manifest_v098.json']=sha(BASE/'release_manifest_v098.json')
    assert checksum_rows==expected_checksums,'SHA256SUMS inventory/content differs'
    approval=manifest['android_validation']
    assert approval['status']=='passed' and approval['passed']==approval['total']==16
    assert approval['temporary_online_sha256']==approved_hashes['docs/experiments/Voyager2_v098_DE_EN.phyphox']
    assert manifest['status']=='published' and manifest['publication_date']=='2026-12-04'
    permanent=manifest['permanent_online_validation']
    assert permanent['status']=='passed' and permanent['publication_authorized'] is True
    assert permanent['experiment_sha256']==approved_hashes['docs/experiments/Voyager2_v098_DE_EN.phyphox']
    assert permanent['qr_sha256']==manifest['hashes']['docs/qr/online_v098.png']
    assert permanent['bluetooth_measurement']=='passed'
    assert manifest['online_qr_url']==manifest['intended_site']+'experiments/Voyager2_v098_DE_EN.phyphox'
    # Manifest und SHA256SUMS dokumentieren den unveränderlichen Release-Tag v0.9.8.
    # Auf main können ausschließlich die unten benannten Dokumentation/Prüfreferenz-Dateien
    # abweichen. Die eigentlichen Experiment-, QR-, ZIP- und Manual-Artefakte bleiben
    # immer bytegenau gegen den veröffentlichten Stand geprüft.
    editorial_paths = {
        'README.md',
        'docs/index.html',
        'docs/BLUETOOTH_GERAETENAMEN.md',
        'docs/IR_RANGEFINDER_057.md',
        'docs/LIZENZ.md',
        'docs/releases/v098/ANDROID_ABNAHME.md',
        'docs/releases/v098/PUBLICATION_PLAN.md',
        'docs/releases/v098/RELEASE_REPORT.md',
        'scripts/check_v098.py',
        'scripts/check_v098_help_translations.py',
        'scripts/fixtures/v098/approved_request.txt',
    }
    for path, digest in manifest['hashes'].items():
        if args.post_release_docs and path in editorial_paths:
            continue
        assert sha(BASE/path) == digest, path
    roots=[]
    approved=(FIXTURES/'approved_texts.md').read_text(encoding='utf-8')
    for lang in ('DE','DE_EN'):
        name=f'Voyager2_v098_{lang}.phyphox'
        old=ET.parse(FIXTURES/'baseline'/name).getroot()
        path=BASE/'docs/experiments'/name
        root=check_experiment(path,'v0.9.8',True)
        roots.append(root)
        for tag in ('data-containers','input','output','analysis'):
            assert canonical(root.find(tag))==canonical(old.find(tag)),tag
        assert technical_views(root)==technical_views(old),'UI technical attributes or sources changed'
        for a,b in zip(root.findall('./export/set/data'),old.findall('./export/set/data')):
            assert a.text==b.text
            assert {k:v for k,v in a.attrib.items() if k!='name'}=={k:v for k,v in b.attrib.items() if k!='name'}
        a=root.find('./views/view'); b=old.find('./views/view')
        assert canonical(a[-1])==canonical(b[-1]),'Copyright representation'
        assert [canonical(n) for n in list(a)[-4:]]==[canonical(n) for n in list(b)[-4:]]
        assert re.search(r'<info label="© 2026.*?/>',path.read_text(encoding='utf-8')).group()==re.search(r'<info label="© 2026.*?/>',(FIXTURES/'baseline'/name).read_text(encoding='utf-8')).group()
        text=root.findtext('description')+' '.join(n.get('label','') for n in root.findall('./views/view/*'))
        assert not re.search(r'\b(wir|uns|unser\w*|we|our|ours|us)\b',text,re.I)
        assert not any(t in text for t in ('v0.9.7','zwölf','twelve','erfolgreich getestet','Android'))
        assert 'IR-ENTFERNUNG' in ''.join(n.get('label','') for n in root.findall('./views/view')[2])
        assert 'IR-ENTFERNUNG' not in ''.join(n.get('label','') for n in root.findall('./views/view')[3])
        assert 'Falls noch Bluetooth-Benachrichtigungen zwischengespeichert sind, deren Verarbeitung abwarten. Erst danach' in text
        # Every approved paragraph must be present in its designated help area.
        for index,section in enumerate(range(2,6)):
            sec=approved.split(f'## {section}. ',1)[1].split(f'## {section+1}. ',1)[0]
            de=re.split(r'### (?:Ausklappbare Anleitung|Hilfe) – Deutsch',sec)[1].split('###',1)[0].strip()
            ps=[p.strip().strip('*') for p in re.split(r'\n\s*\n',de) if p.strip()]
            nodes=[n for n in root.findall('./views/view')[index].findall('info') if n.get('visibility')]
            normalized=restore_help_newlines(deepcopy(root))
            normalized_nodes=[n for n in normalized.findall('./views/view')[index].findall('info') if n.get('visibility')]
            assert [n.get('label') for n in normalized_nodes]==['\n'+p for p in ps]
            assert all(n.get('visibility')==f'help_view_{index+1}' for n in nodes)
    a,b=map(deepcopy,roots)
    b.remove(b.find('translations'))
    restore_help_newlines(b)
    a.find('title').text=b.findtext('title')
    assert canonical(a)==canonical(b),'DE/EN structure'
    en=roots[1].find('./translations/translation')
    strings=en.findall('string');tr={s.get('original'):s.text for s in strings}
    assert len(strings)==len(tr) and all(tr.values())
    visible=set()
    for n in list(roots[1].find('views').iter())+list(roots[1].find('export').iter()):
        for k in ('label','labelX','labelY','name'):
            if n.get(k):visible.add(java_trim(n.get(k)))
    assert visible==set(tr),'Missing or orphan translations'
    assert not re.search(r'\b(we|our|ours|us)\b',' '.join(tr.values())+en.findtext('description'),re.I)
    for index,section in enumerate(range(2,6)):
        sec=approved.split(f'## {section}. ',1)[1].split(f'## {section+1}. ',1)[0]
        english=re.split(r'### (?:Ausklappbare Anleitung|Hilfe) – Englisch',sec)[1].split('###',1)[0].strip()
        ps=[p.strip().strip('*') for p in re.split(r'\n\s*\n',english) if p.strip()]
        nodes=[n for n in roots[1].findall('./views/view')[index].findall('info') if n.get('visibility')]
        assert [english_words(tr[java_trim(n.get('label'))]) for n in nodes]==ps
    check_help(roots[1],approved)
    mutation_checks(roots[1],approved)
    rows=[]
    for line in approved.split('### Alle 26 Spalten',1)[1].split('## 8.',1)[0].splitlines():
        if line.startswith('|'):
            cells=[s.strip() for s in line.strip('|').split('|')]
            if len(cells)==3 and cells[0] not in ('Datencontainer','---'):rows.append(cells)
    data=roots[1].findall('./export/set/data')
    assert [[n.text,n.get('name'),tr[n.get('name')]] for n in data]==rows
    payload=(D/'Voyager2_v098_DE_offline.phyphox.zip').read_bytes()
    assert f'{zlib.crc32(payload):08x}'==manifest['offline_payload_crc32']
    assert hashlib.sha256(payload).hexdigest()==manifest['offline_payload_sha256']
    count=(len(payload)+1327)//1328
    assert count==manifest['offline_qr_count']
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        assert z.testzip() is None
        assert z.read('Voyager2_v098_DE.phyphox')==(BASE/'docs/experiments/Voyager2_v098_DE.phyphox').read_bytes()
    with zipfile.ZipFile(BASE/'docs/downloads/Voyager2_v098_Offline_QR_DE.zip') as z:
        assert z.testzip() is None
        assert z.read('Voyager2_v098_DE.phyphox')==(BASE/'docs/experiments/Voyager2_v098_DE.phyphox').read_bytes()
        assert z.read('Voyager2_v098_DE_offline.phyphox.zip')==payload
        assert len([n for n in z.namelist() if n.endswith('.png')])==count
        expected_pngs={f'QR_{i:02d}_von_11.png' for i in range(1,12)}
        assert {p.name for p in (BASE/'docs/qr/offline/v098').glob('*.png')}==expected_pngs
        for name in expected_pngs:
            assert z.read(name)==(BASE/'docs/qr/offline/v098'/name).read_bytes()
        for name in ('LICENSE','NOTICE'):
            assert z.read(name)==(BASE/name).read_bytes()
    html=(BASE/'docs/index.html').read_text(encoding='utf-8')
    for marker in ('experiments/Voyager2_v098_DE.phyphox','experiments/Voyager2_v098_DE_EN.phyphox',
                   'qr/online_v098.png','qr/offline/v098/QR_01_von_11.png','const total=11;',
                   '`qr/offline/v098/QR_${nr}_von_${total}.png`','manual/v098/Betriebsanleitung_v098.pdf'):
        assert marker in html,marker
    # Check every curated documentation link, including nested release documentation.
    curated_markdown=[BASE/p for p in manifest['hashes'] if p.endswith('.md')]
    for md in curated_markdown:
        for ref in re.findall(r'\]\(([^)]+)\)',md.read_text(encoding='utf-8')):
            url=urlsplit(ref)
            if not url.scheme and url.path:
                assert (md.parent/unquote(url.path)).is_file(),(md,ref)
    parser=SiteLinks();parser.feed((BASE/'docs/index.html').read_text(encoding='utf-8'))
    for ref in parser.refs:
        url=urlsplit(ref)
        if not url.scheme and url.path:assert (BASE/'docs'/unquote(url.path)).is_file(),ref
    print(('PASS v0.9.8 (post-release docs): ' if args.post_release_docs else 'PASS v0.9.8: ') + f'1024 combinations/language; 10 selections, 16 channels, 26 ordered bilingual CSV labels; all measurement XML and UI technical properties unchanged; approved DE/EN help paragraphs, translations, copyright, SHA256 and ZIP CRC32; {count} offline QR segments. Android: 16/16 author-confirmed; permanent Pages QR/Bluetooth test author-confirmed.')

if __name__=='__main__':main()
