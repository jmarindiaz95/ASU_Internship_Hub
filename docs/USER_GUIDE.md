# User guide

Open https://asu-internship-hub.onrender.com/. No account or installation is required. After an idle period, free hosting can take about a minute to wake up.

## Find opportunities

1. Enter a title, employer, or phrase in the search box and select **Search**.
2. Choose career disciplines, then use **Opportunity** to select **Internship**, **Other employment**, or **Career program**. The hub collects regular and senior jobs too.
3. Add career stage, **Working hours**, or **Job Type** filters as needed. Full-time/part-time and on-site/hybrid/remote are different characteristics. Schedule-flexibility evidence can appear in listing details; its filter checkboxes are absent from the current page.
4. Read disclosed pay in the listing details. In version 2.0.2, the **Pay period** labels do not match the API's hourly/annual values, so avoid that selector and the minimum-pay control until corrected. **Not stated** means the information was unavailable or not extracted.
5. Use **Reset** to clear filters when starting another search.

Broad text rules can misclassify a position. Read the original description before deciding whether it matches your needs.

## Understand distance and map locations

- The slider selects 0–30 miles from **ASU Memorial Union**, not from your current location.
- Distance is a straight line, not a driving, walking, or transit route.
- **All jobs** includes available listings whose precise location is unclear.
- **Mapped** shows listings with usable map locations. A point can represent a job worksite or a labeled company reference.
- **Location unclear** shows listings without a clear mapped address. These can remain listed even at a small radius.
- **Company headquarters / company office** and dashed reference markers do not confirm the specific job's worksite. Check the location note and address source.

Drag the map to move it. Scroll, pinch, or use **+ / −** to zoom. **Fit results** recenters the loaded results. Select a marker to inspect listings at that location. Counts can exceed the initially loaded cards; **Load more opportunities** adds another page and its map features.

## Read details and apply

Select **View details** on a card or choose an opportunity from a marker popup. Review working terms, pay, dates, location basis, and source evidence. **First found** is when the collector encountered the listing; **Posted by source** is the publisher's date, when available.

Select **Application details ↗** to continue to the employer or original application page. The hub does not submit an application for you. Confirm requirements, eligibility, deadline, pay, and worksite with the original publisher.

Close the details window with its close button or Escape to return to the results.

## View transit context

Check **Bus routes** or **Light rail** on the map. Each layer can be switched independently and downloads when first requested. Select a route for the available name, direction, or official link.

These are static route alignments. They do not provide individual stops, live arrivals, schedules, transfer instructions, or travel-time estimates.

## Check freshness

Open **Data sources** to see collection results and check dates.

- **Check sources now** requests a collection run; an existing run is reused rather than duplicated.
- Background collection checks sources every 1, 3, or 6 hours while the app is running.
- **Show latest jobs** refreshes the displayed list when new results are available.
- Reloading the browser reads the stored database; it does not force another full collection.

Results with known closure, unavailable pages, passed deadlines, or source checks older than seven days are excluded from current availability. Source failures and listing changes can still cause gaps or delays.

## Troubleshooting

| Problem | Action |
| --- | --- |
| Page is waking up | Wait about a minute, then retry. |
| No matching opportunities | Reset filters, expand the radius, or try a broader search. |
| A listing has no marker | Read its location note; it may have an unclear worksite. |
| Map or tiles fail | Listings may remain usable. Check the connection and reload once. |
| Old results remain during collection | Select **Show latest jobs** when available. |
| Application link is closed or changed | Check the original publisher; source pages can change between scans. |

The public service uses free Render hosting and a separate hosted database. Its database has a 30-day free expiry; continued access beyond the presentation period requires the team to retain or migrate that database.
