# The resilience biome: one idea, many lenses

**Status:** research only. This is a draft, not a schema, a build or a plan. Nothing here has been built, deployed, posted, sent or agreed with anyone.
**Written:** 1 December 2026. The date records when the sources were read; it is not a deadline.
**Shape:** one idea, seen through many lenses. There is no ranking and no ordering by effort.
**Honesty rule:** a value nobody measured is DARK, never zero. Every reading, rate, coupling and threshold here is DARK unless a cited source defines it. Where the sources do not define something, this document says **DARK** or lists it as an open question instead of inventing it.

## The one idea

**A resilience biome is a frame.** Set it up the way SpaceWheat sets up a biome, let it evolve, and forecast on it.

That is the whole idea. Luke Spooner's framing is that there is only one idea here and everything else is a lens on it. The attractor families, the swarm's soil, the check-in sheet and the garden-sharing kit are all views onto, or entry points into, the same biome.

- **Set it up:** declare the biome's terms the way SpaceWheat declares a biome and installs icons into it (Part 1).
- **Let it evolve:** the biome's state changes under its authored evolution and under the evidence that reaches it (Part 2).
- **Forecast on it:** the biome's predicted state is set against the observed state, and the gap is surprise. That is what a frame does (Part 3).

For how the same biome applies at household, station and regional scale, and in sister projects, see [One idea, many applications](one-idea.md).

The earlier version of this document laid out a broad field of seventeen attractor families. They remain, recast as **lenses on one biome** (Part 5).

## Sources read

Public sources, cited by link:

- **SpaceWheat** ([github.com/AQuantumArchitect/SpaceWheat](https://github.com/AQuantumArchitect/SpaceWheat)): [`README.md`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/README.md), [`docs/GAME_CODEX.md`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/docs/GAME_CODEX.md), [`docs/FARMING_A_DENSITY_MATRIX.md`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/docs/FARMING_A_DENSITY_MATRIX.md), [`docs/FOR_PHYSICISTS.md`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/docs/FOR_PHYSICISTS.md), and the glossary entries [`biome`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/Core/Documentation/glossary/biome.md), [`icon`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/Core/Documentation/glossary/icon.md), [`neighborhood`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/Core/Documentation/glossary/neighborhood.md), [`enclave`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/Core/Documentation/glossary/enclave.md) and [`soft_gate`](https://github.com/AQuantumArchitect/SpaceWheat/blob/main/Core/Documentation/glossary/soft_gate.md).
- **Umwelt engine** ([github.com/AQuantumArchitect/umwelt-engine](https://github.com/AQuantumArchitect/umwelt-engine), AGPL-3.0-or-later): [`docs/FRAME_SCHEMA.md`](https://github.com/AQuantumArchitect/umwelt-engine/blob/main/docs/FRAME_SCHEMA.md) (`frame/1`), [`docs/THEORY.md`](https://github.com/AQuantumArchitect/umwelt-engine/blob/main/docs/THEORY.md) (the estimator ladder), [`docs/SPEC.md`](https://github.com/AQuantumArchitect/umwelt-engine/blob/main/docs/SPEC.md) (a world as data), and the public [Umwelt page on The Broadcast](https://lukespooner.com/fleet/umwelt).
- **Cerebral Frame:** [How it works](https://cerebralframe.com/frame) and [How this site is built](https://cerebralframe.com/built-with).
- **The Broadcast** ([lukespooner.com](https://lukespooner.com)): the [Record](https://lukespooner.com/record), the [Projects](https://lukespooner.com/projects) idea flower, and [Strand Theory](https://lukespooner.com/projects/strand-theory).
- **This repository:** [`research/mission/`](../mission/README.md), including the [mission plan](../mission/plan.md).

Informed by private swarm design; details withheld.

---

## Part 1. Set it up: the biome

### 1.1 How SpaceWheat sets up a biome

SpaceWheat separates a biome's setup into layers (glossary: `biome`, `icon`, `neighborhood`; GAME_CODEX §2–§4):

| SpaceWheat layer | What it is there |
| --- | --- |
| **Atom** | A single named state (an emoji): "the smallest named unit of matter." |
| **Biome** | An authored scaffold: a cloud of atoms plus its dissipative (Lindblad) channels and its look. "A biome does NOT carry coherent (Hamiltonian) dynamics of its own, and a biome does not know about icons." |
| **Icon** | "A named two-atom physics record" with two poles. "Icons are the source of coherent dynamics": each carries self-energies, a Rabi coupling and couplings to other icons, which compile into the Hamiltonian `H`. |
| **Signature** | "A set of icons." |
| **Neighborhood** | "One biome paired with a specific induced signature." Only then does a live density matrix ρ exist. |

Terms join by planting: planting an icon "adds a qubit and its `H` terms" to the biome, loads its couplings, activates any dormant dissipative channels whose poles now exist, and rebuilds the operators (GAME_CODEX §4.4). A biome "boots as a bare scaffold."

### 1.2 The same setup for resilience

Mapped onto resilience, as a proposal (none of this is built):

| SpaceWheat | Resilience biome | Status |
| --- | --- | --- |
| Atom | A named state of one part of a household's or group's life (for example "water on hand" or "no water on hand") | Wording DARK |
| Icon | A two-pole term: one question with two named poles. The 12 capability axes in [field-scan.md](../mission/field-scan.md) (shelter_hospitality, food_nutrition, water_security, sanitation_hygiene, energy_power, health_medical, security_safety, communication_info, transport_mobility, tools_manufacturing, governance_coordination, culture_recreation) are the first candidates, one term each | Pole wording DARK |
| Biome | The scaffold for one household, station or group: which states exist and which dissipative channels connect them | Channels DARK |
| Signature | The set of terms installed in that biome | Starts empty |
| Neighborhood | A biome with its installed signature: the live state the frame reads out | Not built |

**Composition.** Inside a biome, installed terms compose by tensor product: n two-pole terms make one 2ⁿ × 2ⁿ density matrix, as in a SpaceWheat biome or an Umwelt cluster. Adding a term grows the space. Between biomes (for example two households, or a household and a station), Umwelt's bridges (`open`, `gated`, `wall`) are the public mechanism, with couplings "learned from zero" that grow "only where they pay" (Umwelt THEORY §5). This document never calls linked households "entangled".

**Plurality as the goal.** SpaceWheat's campaign is won "by composing a biome that physically cannot collapse into one shape": a village whose spectral gap stays small, with many coexisting modes. A resilient household or station is plural in the same sense. This is an analogy; whether a resilience biome computes a spectral gap is DARK (Part 9).

---

## Part 2. Let it evolve

### 2.1 How SpaceWheat evolves a biome

- **Closed (the enclave).** The density matrix evolves by "pure unitary von-Neumann dynamics — `dρ/dt = −i[H,ρ]`", exactly, as `ρ → UρU†` with `U = exp(−iH·dt)`. "Nothing leaks, nothing fades." Closed systems "have no attractors."
- **Open.** Where a biome runs open, its authored Lindblad channels act, and "open systems have attractors, steady states with memory."
- **Measurement.** A strike is a Born-rule measurement that collapses a qubit; in the closed world it is "the only irreversible act."
- **One clock.** Every biome advances a fixed simulated time step per frame of play (GAME_CODEX §4.6).

### 2.2 The rule this biome already follows

Terms in a resilience biome are **held and event-only**. Nothing is clock-based, and nothing decays on a timer. If a term should drift toward unknown when it hears nothing, that is modelled as a predicted state whose uncertainty widens per event, not per hour. This is chosen per term.

### 2.3 How the two fit, and where they do not

What fits:

- Luke's statement is that **biomes evolve**. A resilience biome is not a static record.
- SpaceWheat's closed biome holds its state between measurements ("Nothing leaks, nothing fades"), which matches "held".
- SpaceWheat's lookahead already **re-forecasts on writes**: when anything writes the state, the forecast buffered from the old state is dropped and the engine "forecasts again from there" (GAME_CODEX §4.6). An event-only biome would re-forecast on each event in the same way.
- Umwelt's default observation update (the α-blend: a zero-confidence reading changes nothing, a low-confidence reading moves a belief less) gives a public rule for how evidence moves the state.

Where they conflict, stated plainly:

- **The clock.** SpaceWheat advances every biome on one clock. The resilience frame has no clock. How much "evolution" happens between two events, if any, is **DARK**.
- **Intrinsic dynamics.** In SpaceWheat, `H` comes from authored icon physics. No Hamiltonian terms are designed for resilience terms. Luke has said biomes evolve; what the authored evolution of a resilience biome is beyond that is **DARK**, and this document does not invent it.
- **Open or closed.** Whether a resilience biome is closed (attractor-free) or open (with authored dissipative channels and attractors) is **DARK**. If it is open, the per-event widening in 2.2 is one candidate reading of "fading", not a decided one.
- **Measurement.** Whether a person's mark or a group's documented use acts like SpaceWheat's projective collapse or like Umwelt's weighted blend is **DARK**.

---

## Part 3. Forecast on it

**Forecasting is the frame.** Before evidence arrives, the biome has a **predicted state**: its anticipation. When evidence arrives, there is an **observed state**. The gap between them is **surprise**. The engine only reads and proposes. Nothing ever actuates in a home without the owner's say.

- Umwelt: forecasting is "the same dynamics run forward with no new input," and "a sensor is a forecast at horizon zero."
- Cerebral Frame: the forecast "leans on the fresh numbers, discounts the aging ones, and stops where nobody counts," so every forecast says how far it can see.
- SpaceWheat: the lookahead evolves the biome ahead and re-forecasts from the live state whenever it is written.

For Terrarium, the most useful surprise is at the commons level: an item predicted to be tried that is not, or a region of the biome nobody predicted would draw group use that does. Household-level surprise exists only inside Build a profile (Part 6.2), is shown to the person, and is never used to judge them. Terrarium's own publishing is an action, not evidence: Umwelt "never confuses its own actions with evidence," and [fructose-metric.md](../mission/fructose-metric.md) excludes Terrarium's own demonstrations.

**Forecast horizon.** In an event-only biome, how far ahead a forecast runs (in events, not time) is **DARK**.

### 3.1 Snapshots

A snapshot of the biome is a `frame/1` document: every node current, stale or dark, with its age and source. "A renderer may reshape; it may never promote." A fictional biome with nothing measured, which is the honest starting state:

```json
{
  "schema": "frame/1",
  "subject": "Example household biome (fictional)",
  "as_of": "2026-12-01T00:00:00Z",
  "stale_after_s": null,
  "law": "a value nobody measured is null and renders dark, never zero",
  "producer": {"name": "resilience-biome-draft", "kind": "sample"},
  "nodes": [
    {"id": "water_security", "label": "Water", "value": null, "state": "dark", "age_s": null,
     "source": "no term installed yet", "note": ""},
    {"id": "governance_coordination", "label": "Governance", "value": null, "state": "dark", "age_s": null,
     "source": "no term installed yet", "note": ""}
  ],
  "edges": [
    {"from": "governance_coordination", "to": "water_security", "rel": "feeds"}
  ]
}
```

The threshold is null on purpose: "the producer states the threshold; the renderer never invents one." `frame/1` measures age in seconds, and how an event-only biome expresses current versus stale is **DARK**. The edge is illustrative; its strength is DARK.

---

## Part 4. Triggers on observables

SpaceWheat's story "fires when the live quantum state crosses a threshold." Each predicate is a soft gate, `0.5·(1 + tanh((x − center)/width))`; a flag's predicates combine by geometric mean (`smooth_and`), so "no single weak thread can be masked by strong ones elsewhere," and the flag fires at a combined score of 0.85. Observables it gates on include spectral gap, energy variance, signature growth, atom diversity and standing (GAME_CODEX §7.1). Umwelt's outputs are shadow by default: they decide visibly and dispatch nothing until switched on.

In a resilience biome a trigger never acts on a person or a home. It can only propose an item to the person who owns the biome, inside their consent tier, or wake the swarm to work in a region of the biome. Triggers fire on events, never on a clock. **Which observables drive resilience triggers is DARK** and the owner's call; every centre, width and threshold is DARK until chosen and tested.

---

## Part 5. Lenses on the biome

### 5.1 What a lens is

Each lens below is **one view onto the biome's terms**, not a separate thing. A lens picks out some of the biome's terms (its "terms in view") and the region of the biome where they matter. Lenses overlap because they look at the same biome: Water and Sanitation see some of the same terms, and Care networks sees almost all of them.

Calling these "attractors" means what Luke means by it: regions of a biome that is set up, evolving and being forecast. Where the biome is open, SpaceWheat's sense applies (steady states the evolution relaxes toward). Each region's depth and basin are DARK; the reasons given for why each pulls are qualitative, drawn from the mission research.

Each lens gives the terms in view, why it pulls, signals a frame could hold (all DARK today; "fructose" signals follow fructose-metric.md: exposure, uptake, "tried", and the north star of documented group–item use), the lenses it overlaps with, and **breadcrumbs**: entry points into that region of the biome. Strand Theory's six evidence classes (dwelling, cognition, coordination, cultivation, exchange, life) are noted as a second, coarser lens.

### 5.2 The lenses

#### Lens: Water 💧
- **Terms in view:** water_security, sanitation_hygiene, health_medical. *(Strand class: life.)*
- **Why it pulls:** it is the first thing that fails and the first thing every preparedness source covers. It is concrete and easy to rehearse.
- **Signals:** "tried" on a storage or treatment exercise; group uses of a water item.
- **Overlaps with:** Sanitation, Food and soil (rain catchment, irrigation), Land and ecology (watershed).
- **Breadcrumbs:**
  - What does a blank, printable household water sheet need, and which official source does each line cite?
  - Which open-licensed water-treatment guides exist, and what does each one let a reader do?
  - What would a block-level water plan look like that never records who holds what?

#### Lens: Food, soil and seed 🍎
- **Terms in view:** food_nutrition, governance_coordination. *(Strand class: cultivation.)*
- **Why it pulls:** growing and sharing food is where resilience and self-sustaining nature meet. The landscape research found permaculture, seed-saving, Transition and land-access groups all working here, each in its own directory.
- **Signals:** "tried" on a seed-label or garden exercise; group uses of a garden-sharing kit.
- **Overlaps with:** Water, Land and ecology, Sharing and gift, Coordination (who grants access to a shared plot).
- **Breadcrumbs:**
  - **The garden-sharing meeting kit** (PR #10, second path): purpose, landholder permission, agenda, a blank decision record.
  - How would a seed-packet label record provenance and the steward's sharing terms (landscape gap)?
  - Compare a garden share, a farmland lease and a community land trust by who owns, who uses and who sets terms.
  - How does a permaculture trial written for a farm translate to a back garden?

#### Lens: Sanitation and hygiene 🚽
- **Terms in view:** sanitation_hygiene, health_medical, water_security. *(Strand class: life.)*
- **Why it pulls:** it is the least discussed and fastest-compounding failure after water.
- **Signals:** "tried" on a no-services hygiene exercise; group uses.
- **Overlaps with:** Water, Health.
- **Breadcrumbs:**
  - What is the plainest, most accurate printed guide to living without sewer service for a while, and who already publishes one openly?
  - Which parts of sanitation planning belong to a household and which to a block?

#### Lens: Energy and warmth ⚡
- **Terms in view:** energy_power, communication_info, health_medical. *(Strand class: dwelling.)*
- **Why it pulls:** outages are common and felt by everyone; power keeps medicine cold and phones alive.
- **Signals:** "tried" on an outage drill; group uses.
- **Overlaps with:** Communication (charging), Health (medical devices), Care networks.
- **Breadcrumbs:**
  - What does a household outage card list, in what order, without naming products or prices?
  - How does a block learn who needs power for a medical device without building a list of vulnerable people? (A design question with a privacy answer, not a data-collection task.)

#### Lens: Shelter and hospitality 🏠
- **Terms in view:** shelter_hospitality. *(Strand class: dwelling.)*
- **Why it pulls:** hospitality turns a house from a private store into a node of care. Cohousing and ecovillage groups have long practice here.
- **Signals:** group uses of a hosting agreement template. Any household self-report stays with the household.
- **Overlaps with:** Care networks, Coordination (house rules), Land and ecology (retrofit toward nature).
- **Breadcrumbs:**
  - What would a one-page "hosting a neighbor for a few nights" agreement cover?
  - How do existing cohousing groups adapt a shared-room rule to an existing building (landscape gap)?

#### Lens: Health and first care ⚕️
- **Terms in view:** health_medical, communication_info. *(Strand class: life.)*
- **Why it pulls:** first care is a skill, and skills spread person to person.
- **Signals:** "tried" on a teach-back exercise; group uses. Skill is never inferred about anyone.
- **Overlaps with:** Knowledge and skills, Care networks, Energy.
- **Breadcrumbs:**
  - Which free, reputable first-aid and community-health curricula exist, and what does each let a reader practise?
  - What does a teach-back exercise look like that a household can run without an instructor?

#### Lens: Care networks: who checks on whom 💛
- **Terms in view:** governance_coordination, communication_info, security_safety, health_medical, plus a social dimension with no public axis yet. *(Strand class: coordination.)*
- **Why it pulls:** this is Terrarium's core story, widows and orphans: neighbors who live alone, elders, people with disabilities, children who may be home alone. Father Tree supplies the plan; Mother Mycelium supplies the rehearsal and the care.
- **Signals:** "tried" on a check-in rehearsal; group uses of a check-in sheet.
- **Overlaps with:** nearly every lens. Water, power and health all reach the people who most need them through this region of the biome.
- **A faithful analogy from SpaceWheat:** in its open world, repeated measurement "is the only thing that *keeps* a dying state alive" (the quantum Zeno effect). "Out here, looking is the only way to keep." A check-in is the human version: an unchecked relationship becomes less certain, and checking keeps it. This is an analogy, not a model claim.
- **Breadcrumbs:**
  - **The neighbor check-in sheet** (PR #10, first path): a household plan for checking in if phones fail, plus "who checks on whom".
  - What does a facilitator say when the first contact method fails during a rehearsal?
  - How does a block keep a "who checks on whom" arrangement without anyone holding a roster of vulnerable people?

#### Lens: Safety and watching out 🛡️
- **Terms in view:** security_safety, communication_info. *(Strand class: coordination.)*
- **Why it pulls:** safety as mutual attention between neighbors, not as hardware.
- **Signals:** group uses of a hazard-map exercise.
- **Overlaps with:** Care networks, Communication, Coordination.
- **Breadcrumbs:**
  - Which actions belong to neighbors, which to trained volunteer teams, and which to recovery organizations (landscape gap)?
  - What would a hazard-first page for each National Risk Index hazard link to, with any lookup done in the reader's browser?

#### Lens: Communication and signal 📡
- **Terms in view:** communication_info, energy_power. *(Strand class: coordination.)*
- **Why it pulls:** every other lens depends on a fallback channel when phones and networks fail.
- **Signals:** "tried" on a contact-procedure drill; group uses of a communications guide.
- **Overlaps with:** Care networks, Safety, Energy, Coordination.
- **Breadcrumbs:**
  - What does a neighborhood communications guide need that is free, legal and requires no new purchase?
  - What is the simplest paper fallback when every device is down?

#### Lens: Movement and transport 🚗
- **Terms in view:** transport_mobility. *(Strand class: exchange.)*
- **Why it pulls:** evacuation and supply both depend on moving people and cargo, and vehicles are a large under-shared asset.
- **Signals:** group uses of an evacuation-buddy template.
- **Overlaps with:** Care networks, Sharing and gift, Safety.
- **Breadcrumbs:**
  - What would an "evacuation buddy" agreement between two households cover?
  - How do neighbors share a vehicle in an emergency without formal ownership changes?

#### Lens: Tools, repair and making 🔧
- **Terms in view:** tools_manufacturing, culture_recreation. *(Strand class: cultivation.)*
- **Why it pulls:** repair cafés and tool libraries are already large networks; open hardware publishes designs with licenses.
- **Signals:** group uses of a repair or tool-library starter; forks of an open design (counted as forks, not use).
- **Overlaps with:** Craft and art, Knowledge and skills, Sharing and gift, Energy.
- **Breadcrumbs:**
  - How does a builder judge whether a documented open-hardware build fits a home workshop, and where should they report a correction (landscape gap)?
  - What does a street-level tool library need on one page to start?

#### Lens: Craft and art: the gallery, the glassblower, the maker 🎨
- **Terms in view:** culture_recreation, tools_manufacturing. *(Strand classes: cultivation and life.)*
- **Why it pulls:** people gather where something beautiful or skilled is being made. A gallery, a kiln, a glassblowing bench, a quilting circle or a woodshop gives a group a reason to show up that isn't fear. This may be what keeps every other region of the biome alive, and it is where Terrarium's heart might turn out to be.
- **Signals:** group uses of a making-circle template; published works crediting a Terrarium item (counted as citation, not use, unless the work shows the task).
- **Overlaps with:** Tools, Story and meaning, Sharing and gift, Knowledge and skills (apprenticeship).
- **Breadcrumbs:**
  - What does an open-studio night need to be free, safe and repeatable?
  - Which crafts share equipment or skill with resilience work (for example metalwork with repair, ceramics with water storage, textiles with shelter)?
  - What would a gallery of household-made resilience objects look like, credited to the makers who chose to share them?
  - What does an apprenticeship path look like for a heat craft such as glassblowing, from first class to independent work? (Skill and safety questions only; nothing physical is planned until funded.)

#### Lens: Knowledge and skills 📚
- **Terms in view:** all twelve (skill exists on every axis). *(Strand class: cognition.)*
- **Why it pulls:** this is fructose itself: useful knowledge in use. The landscape research found the answers already exist; the gap is moving between them: finding a source for the task at hand, turning a guide into practice, and turning interest into an agreement.
- **Signals:** every branch of the fructose tree: exposure, saves, copies, citations and forks, "tried", and the north star of documented group–item use. Each is read side by side, never added.
- **Overlaps with:** every lens. It is how any lens's items travel.
- **Breadcrumbs:**
  - **The question-shaped task index** (PR #10): household questions, each answered by an attributed source and one blank exercise.
  - A skills ladder per axis: first task, practice task, teach-back task.
  - Which exercises can a reader run with one other person and no instructor?

#### Lens: Coordination, trust and decisions 🤝
- **Terms in view:** governance_coordination. *(Strand class: coordination.)*
- **Why it pulls:** groups stall at the step between shared interest and a shared decision.
- **Signals:** group uses of a decision-record template; groups are never inferred from individuals.
- **Overlaps with:** Food and soil (garden access), Shelter (house rules), Care networks, Land and ecology (commons governance).
- **Breadcrumbs:**
  - What is the smallest decision record a group can keep: decision, responsible role, open questions?
  - Which governance methods from ecovillages and cohousing transfer to an ordinary street?
  - What would a read-only coordination board look like that holds no personal data?

#### Lens: Story and meaning 🌳🍄
- **Terms in view:** culture_recreation. *(Strand class: cognition.)*
- **Why it pulls:** people act on stories before checklists. Father Tree (building, abundance) and Mother Mycelium (gifting, coordination, care) give the work a shape people can carry. Wayward Station's zones and rings are a worldbuilding layer where the ideas can be played with.
- **Signals:** citations of the story in group material (citation, not use); "tried" on a gathering exercise.
- **Overlaps with:** Craft and art, Care networks, Sharing and gift.
- **Breadcrumbs:**
  - How would a household tell its own resilience story in one page?
  - What does a seasonal gathering look like that rehearses a skill and celebrates it?
  - Which parts of the Wayward Station material work as open worldbuilding that others can extend?

#### Lens: Sharing and gift 🎁
- **Terms in view:** food_nutrition, tools_manufacturing, transport_mobility, shelter_hospitality, plus a social dimension with no public axis yet. *(Strand class: exchange.)*
- **Why it pulls:** the largest free networks found in the field scan are about sharing. Mother Mycelium is the gifting layer.
- **Signals:** group uses of a surplus-sharing template; never a record of who holds what.
- **Overlaps with:** Food, Tools, Transport, Shelter, Craft and art.
- **Breadcrumbs:**
  - How does a block let neighbors offer what they can spare without publishing an inventory of anyone's home?
  - How do existing gift networks handle trust between strangers, and what transfers to a street?

#### Lens: Land and ecology toward self-sustaining nature 🌱
- **Terms in view:** none of the 12 covers this directly. It touches food_nutrition, water_security, shelter_hospitality and culture_recreation. *(Strand class: cultivation.)* This gap is itself a finding: the biome may need a term this lens can see (Part 6.3).
- **Why it pulls:** the mission's long direction is toward self-sustaining nature: soil building, habitat, watershed, nature on the street. Land trusts, Indigenous-led stewardship and permaculture all work here.
- **Signals:** group uses of a nature-on-your-street exercise; all others DARK.
- **Overlaps with:** Food and soil, Water, Shelter (retrofit), Coordination (commons and land trusts), Story and meaning.
- **Breadcrumbs:**
  - What would a term for land and ecology ask, as one two-pole question? (A candidate, not a decision.)
  - How do Indigenous-led organizations explain participation and terms for learning, in their own words? Link only to their own public explanations.
  - What does a nature-on-your-street exercise teach, and how would a group document using it?

### 5.3 Patterns seen through many lenses

These are not lenses. They are patterns that show up through many lenses, and could become shared terms or shared trigger shapes in the biome.

| Pull | What it means here | Where the sources say it |
| --- | --- | --- |
| **Fallback** | Every flow has a second path when the first fails. | The check-in sheet's "when the first method fails" prompt (PR #10) |
| **Rehearsal** | A plan becomes real only when practised; practice is the "tried" mark. | fructose-metric.md, real-world use |
| **Keeping by looking** | A relationship or skill becomes less certain unless checked. | SpaceWheat's Zeno line, "looking is the only way to keep" |
| **Plurality** | No single term or lens carries the biome. | SpaceWheat's small-spectral-gap ending |
| **Learning as identity** | Only learning concentrates who you are. | SpaceWheat, "You are a quantum system too": "the only thing that concentrates identity is *learning*" |
| **Dark is information** | An unknown term is an invitation, not a failure. | `frame/1`: "the count of dark nodes is information, not failure" |
| **Commons without rosters** | Coordination that never builds a list of people, homes or holdings. | fructose-metric.md "never measured"; the plan's "map directories, not people" |

---

## Part 6. The swarm's soil: breadcrumbs into regions of the biome

### 6.1 Soil records

The swarm's soil is a set of **breadcrumbs into regions of the biome**: the entry points listed under each lens in Part 5. How the swarm records, claims and routes them is informed by private swarm design; details withheld.

Only outside evidence counts as evidence. An item the swarm publishes is an action; a person's mark or a group's documented use is evidence.

### 6.2 The household biome as membrane

A household's biome is a **membrane**: the boundary across which evidence may pass from a household to anything else. The consent tier decides what crosses, following the three consent choices in the mission research, in their order.

| Tier | Where the biome lives | What crosses the membrane | What the swarm sees |
| --- | --- | --- | --- |
| **Don't allow** | Nowhere after the session. | Nothing. | Nothing from this person. Every item must still work fully for them, on paper and offline. |
| **Allow cookies** | In the visitor's own browser: accounts, settings, the wishlist and preparedness marks. A small key or pointer can live in the cookie; the whole state does not need to. | Nothing leaves the browser for measurement. | Nothing from this person. The person can see and clear their own biome. |
| **Build a profile** | Server-side. The only tier with deeper modeling, eventually modeling the person's own space (roadmap only). | Item IDs and the states opened, saved, downloaded, requested print, or tried, each explained at the control, visible, editable and deletable. Withdrawal stops collection and clears the profile. | Only aggregates broad enough not to identify anyone; which qualify is an open question (fructose-metric.md). |

Under every tier, these are **never measured**: a person's movements, household location, group membership or relationships; cross-site or cross-device behavior; inferred vulnerability, readiness or skill (fructose-metric.md).

Umwelt's public page describes a property that could make the membrane checkable: every learnable parameter lives on a tracked fiber, so "this did not train on you" is checkable, and a frozen field produces an empty diff. Whether that holds for a per-household biome is **DARK** and the owner's call.

### 6.3 How agents grow the biome

1. **Start from a breadcrumb** and say which lens and terms it touches.
2. **Return a result** that names the breadcrumb it answers.
3. **Propose a term** when a lens sees something no installed term covers: one question with its two poles named in order, the evidence that could bind to it, and the lenses that would see it. Installing it grows the biome, as planting an icon does in SpaceWheat.
4. **No dead vocabulary.** Umwelt's world-authoring gate "refuses to register any world whose declared inputs do not drive the model." A proposed term stays a candidate, DARK, until real evidence drives it.
5. **Grow by PR.** Every change to the biome's setup is a reviewed change in a repository.
6. **Triggers start in shadow.**

Candidate terms visible through the lenses (all DARK; the owner's call): land and ecology, making or craft practice, knowledge in use, and a public social dimension (who checks on whom, sharing).

---

## Part 7. The mission plan is two breadcrumbs

The [mission plan](../mission/plan.md) (merged in PR #10) is one lane through this biome, and a sound one. Its first path, the **neighbor check-in sheet**, is a breadcrumb into the region the *Care networks* lens sees. Its second path, the **garden-sharing meeting kit**, is a breadcrumb into the region the *Food, soil and seed* lens sees. Its **task index** is a breadcrumb seen through *Knowledge and skills*, and is how any lens's items reach a reader.

Nothing here replaces or reorders that plan. Its rules carry over unchanged: free, offline and on paper; no account, purchase or profile needed; attribution without tracking; nothing physical until funded; no rival network or copy of anyone's directory.

---

## Part 8. Rules for working in this soil

- Research and drafts only, unless a separate decision says otherwise. Nothing is posted, sent or agreed with anyone by an agent.
- No invented statistics, prices, partners or endorsements. Quote a platform's figure only with its definition, or mark it **(verify)**.
- No location of any person, household or group, and no rosters of people, homes or holdings.
- Simulated audiences may rehearse counting rules, labeled **simulation**, and never count as evidence.
- Link to groups' own public material in their own words; do not copy their directories.
- Every number DARK until measured; every threshold a named prior until tested.
- Nothing actuates in a home without the owner's say.
- Do not call linked households "entangled".

---

## Part 9. Settled, open, and DARK

### Settled

- **The one idea.** A resilience biome is a frame: set it up the way SpaceWheat sets up a biome, let it evolve, and forecast on it. Everything else is a lens on it.
- **"Strange attractor" means biomes.** Luke's answer: biome setup, evolution and forecasting, as in SpaceWheat and as frames do. The attractor families are lenses on that biome.
- **Held and event-only.** No clock and no timed decay; drift toward unknown, where wanted, is a predicted state that widens per event, chosen per term.
- **Forecasting** is predicted state versus observed state, with the gap as surprise. The engine reads and proposes only.
- **Soil records:** informed by private swarm design; details withheld.

### Open design calls for the owner (DARK)

1. **Trigger observables.** Which observables, if any, drive resilience triggers.
2. **Lens as qubit or as set.** Whether a lens can also be installed as its own term, or stays a view onto a set of terms (this draft assumes a view).
3. **Evolution in the browser.** Whether any part of the biome can evolve client-side under Allow cookies.
4. **The non-training guarantee.** Whether "did not train on you" can be shown for a per-household biome.
5. **New terms and Strand classes.** Whether land and ecology, making, knowledge in use or a social dimension become terms, and whether Strand Theory's six classes become biome axes.

### Also DARK

6. **The authored evolution.** Biomes evolve; the intrinsic (Hamiltonian-style) dynamics of a resilience biome are not designed.
7. **Clock versus events.** How SpaceWheat's one-clock evolution maps onto an event-only biome: how much evolution happens per event, if any.
8. **Open or closed.** Whether a resilience biome has dissipative channels, and so attractors in SpaceWheat's sense.
9. **Measurement.** Whether evidence acts as a projective collapse or a weighted blend.
10. **Forecast horizon.** How far ahead a forecast runs, in events.
11. **Staleness.** How an event-only biome expresses current versus stale in `frame/1`, which counts age in seconds.
12. **Term wording.** The two-pole wording of every term.
13. **Routing by belief.** Undefined until a resilience biome exists.
14. **The soil record's fields.** Withheld.
15. **Spectral gap.** Whether a resilience biome computes one, and whether "plural" can be checked that way.
16. **A gallery's fructose.** Whether a made object that teaches a skill counts as an item.
17. **Identity space.** SpaceWheat holds the player's identity as a density matrix over its own concept axes, which differ from Terrarium's capability axes. Whether a household biome carries one too is open.
18. **Emphasis.** Which lenses, if any, the owner wants emphasized publicly first. This document does not rank them.
