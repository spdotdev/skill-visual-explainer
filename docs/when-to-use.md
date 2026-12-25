# Which picture for which question

The rule in `SKILL.md` ("Choose first") comes from the comparisons on this page, made on 2026-12-25.

## How we tested

- Each question was asked twice, once without and once with the skill: "Make a visual representation of ... Save it as one web page". Same Claude model, one try each, no edits.
- Another, larger Claude model compared the two pages as still pictures, without knowing which was which. It judged every pair twice, with left and right swapped. Both judgements picked the same page in all 16 judged pairs.
- 16 judged pairs on 15 different questions. Usage is the list price Claude Code reports for each run.

## Results

First version: the skill drew physical things in 3D.

| Question | Better page | Why |
|---|---|---|
| Shelf on a French cleat | skill, 3D | Six steps you can follow; the flat drawing had the slanted edge the wrong way round |
| Bend under a sink | skill, 3D | Pipe with and without water side by side; the other page needed clicks |
| Order of wheel bolts | skill, 3D | One picture per step; the other page drew crossing arrows over one wheel |
| Torx or hex screw | normal, flat | A tilted view squashes the outline |
| Pin tumbler lock | normal, moving | The flat cut-through was easier to read than the crowded 3D parts |
| Ball valve on or off | normal, flat | In line or across is quicker to see from above |
| Wall plug in brick | normal, flat cut-through | The small parts in the 3D pictures were hard to recognise |

Score: 3 of 7. We then added the table that chooses the kind of picture.

| Question | Better page | What the skill made |
|---|---|---|
| Phillips or Pozidriv screw | skill | flat |
| Washer in a hose coupling | skill | flat |
| Toilet cistern | skill | flat, with movement |
| Card payment | skill | flat |
| Batteries in a remote | skill | flat |
| Bed frame with hook plates | normal | 3D, which hid the hook |
| Cam lock and dowel | skill | 3D |
| Moving box | skill | 3D |
| Bed frame, second try | normal | flat, but the hooks were drawn too small |

Score: 7 of 9. The last three pairs were made after a second round of changes. After the last bed frame result we added "zoom in until the telling part is large" to the skill and asked the same question a third time. That page won in both judgements. It is not in the score, because trying one question until it wins says little about other questions.

## What it uses

Over all these runs, without the valve and the wall plug and with one extra question that was not judged, the skill used about 1.6 times as much as normal Claude.

## What this does not prove

- One try per page and a small number of questions. Another try can turn out differently.
- The judge was a Claude model, not a person, and it saw still pictures only, so a page that moves could not show its strength.
- [anatomy](https://github.com/wheresryan22/anatomy) was not part of this test. We compared it once, on a wiper guide: Claude wrote about 20,000 characters for 10 pictures with anatomy, and about 1,700 characters for 6 pictures with this skill.
