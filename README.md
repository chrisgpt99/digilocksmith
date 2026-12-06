# digilocksmith.com Shopify theme

The storefront theme for digilocksmith.com, a shop that copies building key fobs, key cards and parking tags. It is built on Shopify's [Dawn](https://github.com/Shopify/dawn) theme (see `DAWN-README.md` and `LICENSE.md`).

## What this theme adds to Dawn

| Feature | Files |
| --- | --- |
| Required key photo, copy route (serial number, mail-in, local visit), serial number and ZIP fields, authorization checkbox on every product tagged `clone-service`. Values are saved on the order as line item properties. | `snippets/clone-order-fields.liquid`, `assets/clone-order.js`, `assets/clone-order.css`, `snippets/buy-buttons.liquid`, `assets/product-form.js` |
| Local service page with a ZIP check and a visit request form | `sections/local-service.liquid`, `templates/page.local-service.json` |
| Bulk order page: contact details, open text box, and a slot for a file-upload app block | `sections/bulk-order-form.liquid`, `templates/page.bulk-order.json` |
| Home page: hero, how it works, tag types, bulk call-out, FAQ | `templates/index.json` |
| Theme settings > Clone service: local ZIP prefixes, home ZIP, radius text, max photo size | `config/settings_schema.json` |
| Order helper: a guided chat on every page that asks what the key looks like, how many, and whether it has a number, then sends the customer to the right product, the bulk form or a local visit. It remembers the conversation from page to page and tells the customer what to fill in when they arrive. | `sections/order-helper.liquid` (in the footer group), `assets/order-helper.js`, `assets/order-helper.css` |
| Brand colors (navy, teal), Inter type, rounded buttons, store announcement | `config/settings_data.json`, `sections/header-group.json` |
| Starter catalog: 6 products with variants and images, ready to import | `setup/products.csv`, `setup/images/` |

"Buy it now" buttons are turned off on clone products because they skip the required fields.

## Store setup

1. **Connect this repo.** Online Store > Themes > Add theme > Connect from GitHub, pick this repo and the `main` branch.
2. **Products.** Products > Import > upload `setup/products.csv`. It creates six products (key fob, key card, sticker tag, wristband, windshield parking tag, garage remote), each tagged `clone-service`, with the renders from `setup/images/` as photos. Shopify fetches those photos from this repo's `main` branch, so merge first, and the repo must be public while you import (you can make it private again afterwards; the photos are copied into Shopify). **The prices in the file are placeholders** ($19.99 to $79.99): set your own before launch.
3. **Pages.** Create a page called "Local service" with handle `local-service` and template `page.local-service`, and a page called "Bulk orders" with handle `bulk-orders` and template `page.bulk-order`. Add both to the main menu.
4. **Local area.** Theme settings > Clone service > Local service ZIP prefixes. The default (`900-918, 920, 921, 923-928, 930`) roughly covers 100 miles around 92704; check it against the area you really serve.
5. **Mail-in instructions.** Settings > Notifications > Order confirmation: add a block that prints your mailing address when an item's `Copy method` is `Mail in my key` (example below).
6. **Bulk photo uploads.** Shopify's contact form cannot take files. Install a form app with file upload (for example Globo Form Builder or Qikify Contact Form, both have free plans) and add its app block to the Bulk order form section; until then the page asks customers to email photos to the store email.
7. **Chat.** The order helper chat is on by default. In Customize > Footer > Order helper chat, pick which product each answer leads to (until you do, it links to all products). For live chat with a person as well, install Shopify Inbox (free).
8. **Domain.** Settings > Domains > Connect existing domain > digilocksmith.com.

Order confirmation snippet for step 5:

```liquid
{% for line in line_items %}
  {% if line.properties['Copy method'] == 'Mail in my key' %}
    <p><strong>Mail your key to:</strong><br>
    digilocksmith, Order {{ order_name }}<br>
    YOUR STREET ADDRESS<br>
    SANTA ANA, CA 92704</p>
    {% break %}
  {% endif %}
{% endfor %}
```

## Checking changes

```sh
npx @shopify/cli@3 theme check --path .
npx @shopify/cli@3 theme dev --store YOUR-STORE.myshopify.com
```
