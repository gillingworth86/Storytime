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

---

## Round 1 results (graph 0.3.0)

| # | Result | Met? |
|---|---|---|
| 1 | All 16 hard scenes in Crusoe have an action, coded by a separate Claude | Yes |
| 2 | With their original codes, all scenes in both samples keep their verdicts | Yes |
| 3 | 1 of 40 scenes had no home. 21 of 40 were close calls, against a limit of 4 | **No** |
| 4 | Not run, because test 3 failed and the rules had to change | Not run |
| 5 | 96 of 96 contradictory solo actions flagged | Yes |
| 6 | One scene has a social action with nobody present: a letter to a neighbour who is absent | **No, as worded** |

**A problem no mark covered:** 22 of the 40 book scenes were judged out of character. Of the 23 scenes that did not match a link, only 3 contradicted the character's traits. In 15 the traits said nothing either way, and 5 used a detailed action with no link from that feeling.

**What strained:**
- Avoid included refusing, so standing up to someone sat between avoid and shape.
- Avoid was only in character for timid people, so escaping slavery counted against a bold character.
- No move covered facing a danger by going into it.
- No pressure covered ambition, betrayal, or danger to someone the character loves.
- Scenes with two actions had no rule for which to record.

## Round 2, set before the rules are changed

Tests 3 and 4 are repeated with the same marks on five new books, because the first five have now been used to change the rules. Test 5 is repeated in full. Two marks are added.

| # | Test | Pass mark |
|---|---|---|
| 7 | False alarms on the new books | At most 1 in 10 scenes that are not turning points are judged out of character |
| 8 | The check still discriminates | With traits reversed, at least half of the scenes that were judged in character on the new books are flagged |

| Kind | Book |
|---|---|
| Self | Strange Case of Dr Jekyll and Mr Hyde, Robert Louis Stevenson |
| World | The Old Man and the Sea, Ernest Hemingway |
| Unseen | Antigone, Sophocles |
| Group | The Scarlet Letter, Nathaniel Hawthorne |
| Person | Wuthering Heights, Emily Brontë |

There is no third round. If a mark is missed again, it is reported as missed.
