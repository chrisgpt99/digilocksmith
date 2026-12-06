"""Writes setup/products.csv (Shopify product import) from setup/catalog.py.
Run: python3 setup/build_products.py"""
import csv, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import catalog

BASE = 'https://raw.githubusercontent.com/chrisgpt99/digilocksmith/main/setup/images/'
cols = ['Handle', 'Title', 'Body (HTML)', 'Vendor', 'Type', 'Tags', 'Published', 'Option1 Name', 'Option1 Value',
        'Variant SKU', 'Variant Inventory Policy', 'Variant Fulfillment Service', 'Variant Price',
        'Variant Requires Shipping', 'Variant Taxable', 'Image Src', 'Image Position', 'Image Alt Text', 'Status']
out = os.path.join(os.path.dirname(__file__), 'products.csv')
with open(out, 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for p in catalog.products():
        body = (f"<p>{html.escape(p['intro'])}</p><ul>" + ''.join(f'<li>{html.escape(b)}</li>' for b in p['bullets'])
                + f"</ul><p>{html.escape(catalog.AUTH)}</p><p><small>{html.escape(catalog.TM)}</small></p>")
        w.writerow({'Handle': p['handle'], 'Title': p['title'], 'Body (HTML)': body, 'Vendor': 'digilocksmith',
                    'Type': p['type'], 'Tags': f"clone-service, {p['coll']}", 'Published': 'TRUE',
                    'Option1 Name': 'Title', 'Option1 Value': 'Default Title', 'Variant SKU': p['handle'].upper(),
                    'Variant Inventory Policy': 'continue', 'Variant Fulfillment Service': 'manual',
                    'Variant Price': f"{p['price']:.2f}", 'Variant Requires Shipping': 'TRUE', 'Variant Taxable': 'TRUE',
                    'Image Src': BASE + p['img'] + '.jpg', 'Image Position': 1, 'Image Alt Text': p['title'],
                    'Status': 'active'})
print('wrote', out)
