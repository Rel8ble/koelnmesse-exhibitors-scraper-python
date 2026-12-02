# Koelnmesse exhibitor scraper (Python): Anuga, interzum, IDS, ISM, ORGATEC exhibitor lists as JSON / CSV

Get the exhibitor list of a Koelnmesse (Cologne) trade fair (Anuga, interzum, IDS International Dental Show, ISM / ProSweets, Anuga FoodTec, ORGATEC, Kind + Jugend, didacta, FSB, aquanale) as clean rows with company name, website, address, hall and stand, brands and product groups, using Python and the [Koelnmesse Exhibitor List Scraper](https://apify.com/rel8ble/koelnmesse-exhibitors-scraper) on Apify. No browser, no login.

> Disclosure: I built this actor; it's a paid tool on Apify (new Apify accounts get free monthly credit to try it).

## Quick start

```bash
pip install -r requirements.txt
export APIFY_TOKEN=<YOUR_APIFY_TOKEN>
python example.py anuga --countries DE IT --limit 0
python example.py interzum --keywords hinges "drawer slides"
python example.py --from-json sample.json      # offline demo on 20 real rows
```

## Python

```python
from apify_client import ApifyClient

client = ApifyClient("<YOUR_APIFY_TOKEN>")
run = client.actor("rel8ble/koelnmesse-exhibitors-scraper").call(run_input={
    "fairs": ["anuga"],
    "countries": ["DE", "IT"],          # ISO codes or English names
    "keywords": ["honey"],              # the directory's own full-text search
    "maxResultsPerFair": 0,             # 0 = the whole list
})
for e in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(e["hallStand"], "|", e["companyName"], "|", e["country"], "|", e.get("website"))
```

## Node

```javascript
import { ApifyClient } from 'apify-client';
const client = new ApifyClient({ token: '<YOUR_APIFY_TOKEN>' });
const run = await client.actor('rel8ble/koelnmesse-exhibitors-scraper').call({
    fairs: ['ids', 'orgatec'], maxResultsPerFair: 0, withWebsiteOnly: true,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items.length, 'exhibitors');
```

## Input

| field | what it does |
|---|---|
| `fairs` | `anuga`, `interzum`, `ids`, `ism`, `anuga-foodtec`, `didacta`, `kind-jugend`, `fsb`, `orgatec`, `aquanale`, `all`, or a fair's "list of exhibitors" page URL |
| `keywords` | runs the directory's full-text search for each word (`honey`, `hinges`, `implant`) and keeps only those exhibitors |
| `countries` | exhibitor countries, ISO code or English name; checked on the list row, so other countries cost no extra requests |
| `halls` | keep only stands in these halls (`3.2`, or `10` for 10.1 and 10.2) |
| `nameContains` | keep only companies whose name contains this text |
| `withWebsiteOnly` | skip exhibitors without a website |
| `includeDetails` | default `true`: reads each public profile for address, website, products, brands and product groups (same price); `false` = list rows only |
| `maxResultsPerFair` | rows per fair, default 20, `0` = everything |

## Output (one real row, Anuga 2025, trimmed)

```json
{
  "fair": "Anuga",
  "edition": "Anuga 2025",
  "companyName": "Buram GmbH",
  "website": "https://www.buram.de",
  "street": "Fabrikstr. 9a",
  "postalCode": "16761",
  "city": "Hennigsdorf",
  "country": "Germany",
  "countryCode": "DE",
  "hallStand": "Hall 3.2 | A030",
  "brands": ["Balim Honey", "bee garden", "BIQ Honey", "Buram Honey"],
  "productGroups": ["Jams", "Fruit spreads", "Honey", "Other spreads", "Organic honey"],
  "catalogue": {
    "Trend subjects": ["Halal", "Kosher", "Organic products", "private label"]
  }
}
```

`example.py` on the bundled `sample.json` (20 real Anuga rows from a 15 Nov 2026 run):

```
20 exhibitors, 15 with a website -> exhibitors.csv
Top countries:
     3  Brazil
     3  Argentina
     2  Germany
     2  Italy
     2  Mexico
Busiest halls: 3.1 (3), 9.1 (3), 8.1 (3)
Top product groups: Associations and organisations (2), Grains (2), Kernels (2), Other meat products (2), Jams (1)
5 offer private label: Buram GmbH, Frischpack GmbH, Natural Dehydrated Veg. Pvt. Ltd., 3A Management Corp Frontier Bakery, BFB FOODS BRASIL
```

In that 20-row sample: country and stand list 20 of 20, hall 18, website, street and city 15, product groups 15, brands 11.

## Fairs covered (approximate directory sizes, 15 Nov 2026)

Anuga 4,000 | interzum 1,600 | IDS 1,400 | ISM / ProSweets 1,400 | Anuga FoodTec 1,100 | didacta 700 | Kind + Jugend 650 | FSB 550 | ORGATEC 500 | aquanale 300 | `all` about 12,000.

## Ideas

- Importer and distributor sourcing: every Anuga exhibitor in a product group (`Honey`, `Organic honey`) with its target markets.
- Private-label hunting: filter `catalogue["Trend subjects"]` for `private label` (`example.py` prints them).
- Pre-show planning: everyone in your hall with stand numbers before the doors open; schedule the run weekly to catch late sign-ups.

## Price and limits

- $0.90 per 1,000 exhibitors, no start fee; failed requests are not charged.
- Phone, fax and e-mail are not collected: the fair sites show them only to logged-in users and the actor never logs in. Contact-person names are not collected either.
- Each fair shows the edition its directory currently lists (`edition` says which).

Store page: https://apify.com/rel8ble/koelnmesse-exhibitors-scraper
Sibling fairs: [Messe Frankfurt](https://github.com/Rel8ble/messe-frankfurt-exhibitors-scraper-python)

Need a custom scraper or a ready dataset? Hire me on Fiverr: https://www.fiverr.com/rel8ble

MIT licensed.
