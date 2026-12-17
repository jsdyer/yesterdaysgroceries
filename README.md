# Yesterday’s Groceries

[Open Yesterday’s Groceries](https://coolcode.ca/yesterdaysgroceries/) · By Jeffrey Dyer

Fill a grocery basket at historical Canadian prices. Print a period receipt or hide the date and see if you can guess the year.

<!-- coolcode:guide -->
Build a period receipt or play Guess the year. In the Year Book collection one of each matched package totals $3.15 in 1935 and $55.04 in 2008. The supermarket offers 51 groceries from January 1995 to February 2022.
Open a compatible receipt in Pantry Prices to check each item’s change. For the 1935 Year Book basket, compare the $55.04 grocery bill in 2008 with $49.57 of equivalent buying power in Inflation Basket.
<!-- /coolcode:guide -->

### Follow a receipt

Pantry Prices can break down both dates for shared historical packages. The link appears only for a complete basket that fits a single Pantry Prices table. That excludes dates spanning its two urban tables, 1914–1959 and 1960–1970. The earlier retail survey uses exact Statistics Canada vector IDs. Dates, shelf and package counts travel in the URL fragment. Incoming baskets from Pantry Prices must match every item at both dates.

Inflation Basket receives only the first total in thousandths of a dollar and the two years in a URL fragment. When both dates fall in one year it opens the latest published month as the comparison. The destination uses historical all-items CPI. Keep `web/connections.mjs` in sync with the two receiving tools and check `node --test tests/connections.test.mjs` after extending the shared package list.

## Sources and interpretation

The independent historical edition uses Canadian dollars. The annual urban and Year Book files reuse the [Pantry Prices transcriptions](https://github.com/jsdyer/pantryprices/tree/b21878b31022372c0b6f56b13dea88f694e053ef/sources) of Dominion Bureau of Statistics and Statistics Canada publications. Each row links to its physical PDF page. The older urban series covers five goods in 1914–1970. The Year Book compares the ten matching Table 25.b packages. The discontinued [monthly national retail survey](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000201) provides the supermarket. No interpolation bridges the collections. Adapted under the Statistics Canada Open Licence.

Prices are integer thousandths of a dollar. Totals round once. A missing selected price prevents a total. Purchasing power uses [annual Canadian CPI](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000501), vector v41693271, through 2025. Quiz rounds sample a collection with four or more years, then a period, five available goods and three distractor years. Scores are local to the tab.

## Expand or customize

Run python3 scripts/import_prices.py PANTRY_SOURCES_DIR 18100002-eng.zip 18100005-eng.zip using the pinned CSV directory above and Statistics Canada table downloads. Inspect changes before committing. In web/data/settings.json adjust the default collection, package limit and each shelf’s label, opening period and product IDs. New shelves need a matching JSON file with title, detail, items and periods following urban.json. Include direct source URLs for every non-survey price. Keep original editions separate. This is a fixed historical collection without scheduled checks.

## Build, test and publish

Use Python 3.12 and Node 24. The ordinary build requires no network. Install browser test support once with `python3 -m pip install -r tests/browser-requirements.txt` and `python3 -m playwright install chromium`.

```sh
node --test tests/*.test.mjs
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 tests/browser_smoke.py
python3 -m http.server 8000 --directory dist
```

Commit the reviewed inputs, source, tests, tool.json and this guide. Push main with GitHub Pages set to GitHub Actions. Verify the published link and source dates. In the CoolCode hub follow docs/tool-lifecycle.md, import the guide with `python3 scripts/sync_guides.py --with-manifests --tool yesterdaysgroceries`, regenerate README and check the catalogue, Worker and watchdog registrations. Assets stay project-relative. The final build adds the shared search navigation.

## Privacy

No account, ads or saved profiles. Controls run in the browser. A shared link can include selections in its fragment. The shared counter receives aggregate tool events without the entered values. Following a source or related search opens its destination.
