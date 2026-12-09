# Lists and CRM imports

## Company and people lists
- Apollo or AI Ark: preview, then create and `listBuilds_run`. When the user names no provider, explain the difference that matters and recommend one.
- One project keeps one Workbook. For each search after the first — per region, account batch or persona — or into a Workbook the user names, pass `workbookId` so the List becomes its own Dataset there. Pass a List's `datasetId` to add `resultLimit` more with its saved filters; different filters take `workbookId` instead.
- Keep the import cap, preview size, qualified-result target and filter values separate. Pass the cap as `resultLimit` on every preview, with the filters the import will use.
- A preview authorizes nothing. Show the candidates, the scope searched, the estimated cost and which criteria stay unverified; provider matches are not verified customers.
- For new people, drop anyone already in the CRM or Dataset before counting; ask what "new" means when unclear. Pick the cheapest mode with the fields the deliverable needs.
- On continuation keep criteria, exclusions and destination, and exclude already delivered entities by a stable id, not by name.
- After an import, read every row and report the count saved; flag any mismatch with the import's own count.

## CRM imports
- `hubspotDatasetSources_create` or `salesforceDatasetSources_create`. In the first question round, unless the ask settles them, ask both: a list, all records or a filter; and, as its own question, whether a list should be mirrored (members who leave the list leave the Dataset) or only add and update, recommending mirror when the Dataset should match the list.
- `attioDatasetSources_create` imports the records of one Attio object, optionally narrowed by an Attio filter; it has no list or mirror. `attioDatasetSources_sync` adds the records created in Attio since the last import. A `schedule` on create, or `datasets_setDatasetSourceSchedule`, does the same at most every 10 minutes. Neither updates or removes existing entries.
- Downstream work waits for the import to complete; report a failed or partial import and ask before processing it.
