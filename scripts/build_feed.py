import json, yaml
from pathlib import Path
from xml.sax.saxutils import escape

cfg = yaml.safe_load(open('config.yaml', encoding='utf-8'))
base = cfg['pages_base_url']
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<Ads formatVersion="3" target="Avito.ru">']
for p in sorted(Path('items').glob('*.json')):
    it = json.load(open(p, encoding='utf-8'))
    if not it.get('active'):
        continue
    imgs = ''.join(f'<Image url="{base}/images/{escape(i)}"/>' for i in it['images'])
    out.append(f'''<Ad>
<Id>{escape(it['id'])}</Id>
<Category>Запчасти и аксессуары</Category>
<GoodsType>Запчасти</GoodsType>
<ProductType>Легковые шины</ProductType>
<AdType>Товар приобретен на продажу</AdType>
<Title>{escape(it['title'])}</Title>
<Description><![CDATA[{it['description']}]]></Description>
<Price>{int(it['price'])}</Price>
<Address>{escape(cfg['city_address'])}</Address>
<ContactPhone>{escape(cfg['contact_phone'])}</ContactPhone>
<ManagerName>{escape(cfg['manager_name'])}</ManagerName>
<ContactMethod>{escape(cfg['contact_method'])}</ContactMethod>
<Condition>{escape(it['condition'])}</Condition>
<Brand>{escape(it['brand'])}</Brand>
<Model>{escape(it['model'])}</Model>
<TireSectionWidth>{it['width']}</TireSectionWidth>
<TireAspectRatio>{it['aspect_ratio']}</TireAspectRatio>
<RimDiameter>{it['rim_diameter']}</RimDiameter>
<TireType>{escape(it['tire_type'])}</TireType>
<Quantity>{it['quantity']}</Quantity>
<Images>{imgs}</Images>
</Ad>''')
out.append('</Ads>')
Path('site').mkdir(exist_ok=True)
Path('site/avito.xml').write_text('\n'.join(out), encoding='utf-8')
