# Fructose: measuring useful knowledge in use

**Fructose is the dissemination of a useful item to someone who puts it to use.** An item is a guide, checklist, skill exercise, or coordination template with a named task a reader can carry out. Father Tree material can teach someone to make something. Mother Mycelium material can help neighbors share that skill or coordinate the work. A free wing can serve either purpose without a purchase, account, or physical Terrarium site.

Consider a free, Ready.gov-aligned household communication plan. Opening the guide is **exposure**. Saving a blank copy is **uptake**. Trying the contact procedure with another household is **real-world use**. A reader can go straight from the page to the exercise without leaving a measurable trace. For topic selection, use the [Ready.gov alignment and reuse notes](../ready-gov-alignment.md) and the [search-intent research](../search-terms.md).

## Metric tree

**North star — distinct group–item pairs with documented real-world use.** Count one pair when an independent group identifies a Terrarium item and describes a concrete task it carried out with it, or publishes a work product that demonstrates that use. A hypothetical qualifying example is a group’s public drill summary describing how it used the communication plan to test its contact procedure. A resource list linking to the blank plan qualifies only as a citation.

Give each distinct task resource a stable catalog ID. Translations, revisions, formats, and minor variants share the original ID. Match a group by its public organizational identity, including known aliases. A reviewer records the group, item ID, qualifying action, and organizational source. Count the pair once across sources and repeat uses. Hold ambiguous matches out of the total, withdraw unsupported records, and exclude Terrarium’s own demonstrations. This unit measures documented spread across groups and tasks. It misses private household practice and repeat value within a group, and it cannot establish that the exercise improved preparedness.

| Supporting branch | Unit and counting rule | How to resist inflation | What remains unknown |
| --- | --- | --- | --- |
| Exposure · reach | Distinct consenting profiles that opened an item, once per profile and item. The number of distinct people reached across all tiers is unmeasured. | Collapse reloads, revisions, and repeat visits under the same item ID. Label any separate delivery total in requests. | A profile may be shared, one person may have several, and opening a guide does not show comprehension. |
| Uptake · saves | Profiles with an explicit saved mark for the item. | Count the current mark once. Removing it removes the count. | A saved guide may never be read or used. Browser-only saves are invisible centrally. |
| Uptake · copies | Profiles that downloaded the guide and profiles that requested a print, reported separately per item. | Mark a download on a completed file response where observable, and a print request on an explicit print command. Count each mark once per profile and item. Exclude previews. | A download may sit unopened. A print command cannot confirm a paper copy or say who used it. |
| Uptake · off-site circulation | Distinct citing group–item pairs and published forks, in separate columns. | Collapse repeated citations from one group. Treat mirrors as copies of the same fork. Retain the source’s unit when only a platform total exists. | Attribution and forks show a path for distribution. Either can exist without anyone trying the task. |
| Real-world use · individual practice | Profile–item pairs explicitly marked “tried” after attempting the named skill. | Require a deliberate self-report, count the pair once, and let the person correct it. | An attempt is self-reported. It establishes neither mastery nor a group use. |
| Real-world use · group reuse | Group reports and public work products that meet the north-star evidence rule. | Review the described action and count its pair once even if a report, fork, and citation all document it. | Reporting is voluntary. Groups that share their work publicly are easier to observe. |

Read the branches side by side. Adding profiles, requests, and group uses would count different units and could count the same act several times. No common denominator covers all three consent choices. For reporting under the planned fiscal sponsorship, label each figure with its unit, source, and coverage. Use “unmeasured” where a collection path is absent. Sales, affiliate conversions, and grant awards have no place in this calculation. See the [fiscal-sponsor research](../grants-and-fiscal-sponsors.md).

## Instrumentation by consent choice

| Choice | Where the signal lives | What Terrarium can report |
| --- | --- | --- |
| **Don't allow** | Serve the guide without an analytics event. Discard session state when the session ends. Keep no visitor mark, request log, or identifier, including at the hosting layer. | Leave reach and uptake unmeasured. Default to no counter. A coarse server-side total of responses served could measure delivery volume if the hosting layer retains only the total. |
| **Allow cookies** | Keep settings and saved or tried marks in the visitor’s browser. Let the visitor inspect and clear them there. | The visitor can see their own marks. Terrarium receives no marks or counts under the browser-only promise. An anonymous aggregate ping would still move information off the device and introduce analytics outside the profile tier. It would require a change to the privacy policy **and** consent wording, plus a fresh, optional opt-in before transmission. |
| **Build a profile** | With profile consent, store the profile’s item IDs and only the states needed for these measures, such as opened, saved, downloaded, requested print, or tried. Explain what each action records at the control. | Count eligible profiles by item and state. Show the person the same records in their profile, including which claims they made themselves and which actions the site observed. Offer edits, removal of individual marks, and deletion of the profile. |

For **Don't allow**, counting distinct people would require recognizing a return visit. Even an ostensibly anonymous total can single someone out if it is broken down by a rare guide, a small group, or a precise access time. Any operational counter must aggregate at collection without those dimensions or a trail from which requests can be reconstructed.

For **Build a profile**, an explicit save can support an editable interest such as “communication planning.” Show the source mark beside that suggestion. A download alone cannot establish skill or readiness. Recompute profile aggregates from the surviving records when someone corrects a mark, deletes their profile, or moves to a lower tier. Stop profile collection on withdrawal and clear the server-side profile. Keep existing browser-only marks on the device unless the person explicitly chooses which to import. Publish only sufficiently broad aggregates to avoid identifying a contributor, including through differences between published totals.

## Off-site dissemination

Give each shareable item a plain attribution line with its title, applicable license, and the same canonical link in every copy, including print editions. Clear reuse rights for the text and included assets before labeling the item open-licensed. The attribution link lets a reader find the source and a reviewer recognize a derivative. It needs no recipient codes, redirects, pixels, or referral logs. Use the [Ready.gov alignment map’s reuse guidance](../ready-gov-alignment.md) for preparedness material.

- **Distribution.** A publishing platform’s aggregate downloads or fork count can be quoted with the item, source, and platform’s definition. Mark an unknown counting method **(verify)** and leave that figure out of reported engagement. Keep platform totals separate when their coverage overlaps. Leave offline circulation unmeasured unless a source actually counts copies.
- **Citation or adaptation.** An organization’s public resource list can establish a citation. A published adaptation can establish a fork. Record the canonical item and organizational artifact, without collecting contributor handles, click histories, or the names of readers.
- **Use.** An organization can voluntarily publish a reuse report naming the item and the task it carried out. A reviewer can also use an existing organizational work product, such as a drill summary. Retain a reference to a group-level source and a short description of the qualifying action, leaving out personal details. A report that cannot safely establish a distinct group and item stays outside the north star. A claim about workshop attendance never becomes a count of people who used the item.

The [ecocommunity methods inventory](../partners-ecocommunities-2.md) suggests looking for reusable practices. The [municipal models](../partners-municipal-2.md) and [recovery coordination research](../recovery-partners-2.md) suggest formats such as library handouts and group exercises. These are candidate contexts for the rubric. An entry in a directory supplies no evidence that a group has used Terrarium material.

## What we will never measure

- A person’s movements, household location, membership in a group, or relationships with other readers.
- Cross-site or cross-device behavior, including through fingerprints, hashed network addresses, or individualized attribution links.
- Inferred vulnerability, emergency readiness, or skill mastery from searches, purchases, downloads, or silence.

## Simulated audiences

Rehearse the counting rules with fictional records kept apart from live sources. For example, give a simulated group a download, a citation, and two descriptions of the same drill. The rehearsal passes if the duplicate descriptions resolve to one group–item pair. Label the result **simulation** and keep it out of engagement totals, reporting denominators, and sponsor claims. Until a real source and review process exist, the corresponding metric is **unmeasured**.

## Open questions for the owner

- Which task defines a distinct item when a guide is split or adapted?
- What evidence is sufficient to resolve an ambiguous group reuse report?
- Which profile aggregates are broad enough to publish safely?

## Recommended next issues

- Assign stable item IDs and attribution lines to free guides
- Design the profile marks view and consent-withdrawal flow
- Rehearse the group reuse rubric with isolated fictional records
