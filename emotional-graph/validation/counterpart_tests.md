# Counterpart Change: Tests Set in Advance

Written and committed before any change to the graph, so the pass marks can't be moved to suit the result.

**The change being tested:** the graph assumed every behaviour is aimed at another person. Version 0.3.0 records who or what is on the other end.

## Baseline (graph 0.2.0)

| Story | Hard scenes | In character | Out of character | No action fits |
|---|---|---|---|---|
| Sample: The Tide Ledger | 10 | 9 | 1 | 0 |
| Sample: Two Clocks | 6 | 6 | 0 | 0 |
| Robinson Crusoe | 16 | 9 | 3 | 4 |

In Crusoe, four more scenes (6, 11, 13, 15) have an action that doesn't meet its own definition, because the action needs another person and there isn't one.

## Pass marks

| # | Test | Pass mark |
|---|---|---|
| 1 | Crusoe | Every hard scene has an action that fits its definition |
| 2 | The two sample stories | Same verdict for every scene, or the change explained |
| 3 | Five unseen books, mapped by a separate Claude | No hard scene without a home; at most 1 in 10 a close call |
| 4 | Two blind raters on those books | At least 85% agreement on target and on move |
| 5 | Wrong on purpose | Solo actions that contradict a character's traits are flagged |
| 6 | New story about someone alone, built by a separate Claude | No social action where nobody is present |

## The five books

One led by each kind of counterpart. None was used to design the change.

| Kind | Book |
|---|---|
| Self | The Picture of Dorian Gray, Oscar Wilde |
| World | Journey to the Centre of the Earth, Jules Verne |
| Unseen | Oedipus Rex, Sophocles |
| Group | An Enemy of the People, Henrik Ibsen |
| Person | Emma, Jane Austen |
