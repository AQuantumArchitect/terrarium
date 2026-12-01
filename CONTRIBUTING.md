# Contributing to Terrarium

Thank you for wanting to help. Terrarium is a place for everybody to work on the same project: one shared frame, many regions, many hands.

All contributions are licensed under [CC BY-SA 4.0](LICENSE), the same license as the rest of this repository. By opening a pull request you agree to share your contribution under it.

## Ground rules

- **Public sources only.** Every fact should come from a public page or document you can link. If you could not confirm something, write **unverified**. If nobody has measured it, write **DARK**, never zero.
- **Public organizations, not partners.** Listing an organization records that it exists and what it publicly offers. Do not describe anyone as a Terrarium partner, sponsor or endorser unless that organization has said so publicly.
- **No personal details.** Use official websites, contact forms and organization or program emails that the organization itself publishes. Leave out personal phone numbers, personal emails, home addresses and private individuals, even when a page shows them. Don't describe where you or anyone else lives.
- **No invented numbers.** Amounts, deadlines and counts come from the linked source, with the date you read it.
- **Research is not outreach.** Mapping an organization is not contacting it. If you do reach out to a group, speak for yourself, not for Terrarium.

## Map your own region

The Ventura County and Santa Barbara County files are one worked example: the founder's region, mapped so others can build the same kind of map for wherever they are. Use them as models:

| Layer | What it covers | Worked example |
| --- | --- | --- |
| 1. Grants and fiscal sponsors | Fiscal sponsors a volunteer group could use, state and federal programs still running, community and corporate foundations, academic partners, and what has closed | [grants-and-fiscal-sponsors.md](research/grants-and-fiscal-sponsors.md) |
| 2. Municipal and emergency programs | County and city emergency management, CERT, preparedness campaigns, fire safe councils, VOADs, Red Cross, libraries and schools acting as hubs | [partners-municipal.md](research/partners-municipal.md), [partners-municipal-2.md](research/partners-municipal-2.md) |
| 3. Recovery and mitigation | Recent disaster declarations, hazard mitigation plans and their schedules, long-term recovery groups, recovery funding | [disaster-recovery-funding.md](research/disaster-recovery-funding.md), [recovery-partners-2.md](research/recovery-partners-2.md) |
| 4. Community groups | Eco-villages, cohousing, Transition groups, permaculture and gardening groups, mutual aid, and other groups already doing this work | [partners-ecocommunities.md](research/partners-ecocommunities.md), [partners-ecocommunities-2.md](research/partners-ecocommunities-2.md) |

### Steps

1. **Pick a region** you can research well, usually a county or a metro area.
2. **Copy the template:** `research/regions/TEMPLATE.md` to `research/regions/<country>-<state-or-province>-<region>.md`, for example `research/regions/us-or-multnomah.md`. Use lowercase and hyphens.
3. **Fill in the four layers.** Start with whatever you know best. A partial map with good sources is welcome; mark empty sections **DARK**.
4. **Cite everything** in the Sources section, with the date you read each page.
5. **Add a line** for your map to [research/README.md](research/README.md) under "Regional maps".
6. **Open a pull request** (below).

#### Check your map

Run `python scripts/check_region.py` before opening a pull request.

## How to submit a pull request

1. Fork this repository on GitHub.
2. Create a branch, for example `region/us-or-multnomah` or `fix/stale-link-cert`.
3. Make your change and commit it with a short, plain message, for example `regions: add Multnomah County, OR`.
4. Open a pull request against `main`. Say what you added, which region it covers, and anything you could not confirm.
5. A maintainer reviews it in the open. Expect questions about sources; that is how the maps stay trustworthy.

Small fixes are just as welcome: a stale link, a program that closed, a better source. If you are unsure where something goes, open an issue and ask.
