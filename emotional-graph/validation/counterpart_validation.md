# Counterparts and Moves – Schema Definition and Validation

Added in version 0.3.0, revised in 0.3.1 after the first round of tests.

## Why

Until 0.2.0 the graph assumed every action was aimed at another person. Layer 4 required behaviours to be "Interpersonal", and no link recorded who caused a pressure or who an action was aimed at. A character alone on an island had no valid behaviour for building, praying, enduring or holding back.

---

## Counterparts: who or what is on the other end

Judged by how the character treats it. Ask in order and stop at the first yes.

| Order | Kind | Question |
|---|---|---|
| 1 | **Self** | Does the character know it as part of themselves: mind, body, illness, habits, past or own death? |
| 2 | **World** | Is it something the character does not credit with a will or feelings: nature, places, objects, machines, work, information or chance? |
| 3 | **Unseen** | Does it have a mind to them but cannot be met: God, fate or the dead? |
| 4 | **Group** | Is it people acting as a body, through rules, roles or numbers, with no one particular person doing it, or two or more people acting together? |
| 5 | **Person** | Is it anyone else, including an animal, ghost or machine they treat as someone? |

Used in three roles: **source** (what puts the pressure on), **target** (what they act on) and **beneficiary** (who it is for, if not themselves).

## Moves: what the character does about it

Judge the action that most changes what happens next.

| Order | Move | Question | Traits that suit it |
|---|---|---|---|
| 1 | **Avoid** | Are they getting away from it, hiding from it, keeping something from it, or keeping it out of mind? Openly refusing or standing up to it is Shape. | low RSK, low EMS, low VLT, low RSL, low ASS, low CSC, low SIN, low WRM, high AGR, high RSK |
| 2 | **Learn** | Are they finding out about it or trying to understand it? | high CRT, high OPN, high CTL, high SIN |
| 3 | **Hold** | Are they bearing it, waiting or holding back, without trying to bring anything about? | high CSC, high EMS, high RSL, high VLT, high HUM, high AGR, low ASS, low RSK |
| 4 | **Adapt** | Are they changing or submitting themselves to suit it? | high AGR, high OPN, high SIN, high RSL, high FAI, low DOM |
| 5 | **Join** | Are they acting mainly for its good, or to be closer to it? | high WRM, high EMP, high SIN, high EXT, high VLT, high AGR |
| 6 | **Shape** | Are they trying to change, use, make, stop or destroy it, stand up to it, or go into it despite the danger, whoever benefits? | high DOM, high ASS, high CTL, high CSC, high RSK, high RSL, high FAI, low AGR |

Adapt does not apply to Self: changing yourself to suit yourself is Shape.

## The 29 combinations

| | Self | World | Unseen | Group | Person |
|---|---|---|---|---|---|
| **Avoid** | avoid their own thoughts | flee, shelter | turn from faith, not think of the dead | leave, hide | withdraw, deflect |
| **Learn** | look hard at themselves | explore, examine | look for a sign | work out the rules | ask, watch, investigate |
| **Hold** | restrain themselves | endure, wait it out | keep faith without an answer | put up with it | stay silent, wait |
| **Adapt** | not used | make do | obey, repent | conform | placate, give way |
| **Join** | look after themselves | tend, protect, enjoy | worship, remember | serve, belong | help, open up |
| **Shape** | push, train, punish themselves | build, repair, take, destroy | plead, bargain, defy | rebel, rally | lead, persuade, fight |

The 21 behaviours cover 8 of these: avoid, adapt, join and shape, toward a group or a person. They are kept as detailed patterns inside those cells.

## Where the 21 behaviours sit

Two raters sorted them from their definitions without seeing each other's answers. They agreed on the move for 20 of 21. Performing was split between shape and adapt, and is placed in shape because it works on what others think.

| Move | Behaviours |
|---|---|
| Avoid | Withdrawing, Deflecting |
| Learn | none |
| Hold | none |
| Adapt | Mirroring, Conforming, Placating |
| Join | Helping/Caregiving, Collaborating, Vulnerability Disclosure, Nurturing, Storytelling, Intimacy-building |
| Shape | Dominating, Performing, Competing, Seeking Reassurance, Rebelling, Boundary-setting, Challenging, Signalling Status, Controlling Behaviour, Attention-seeking |

---

## Nodes added

| Node | Layer | Why it passes | Evidence |
|---|---|---|---|
| Body (BOD) | Drives | Not reducible to Safety: a starving person will accept danger to eat. | Judgement. The universality of bodily need is not in doubt; its place in this graph is untested. |
| Futility (FUT) | States | The sense that nothing one does makes a difference. Distinct from Anxiety, which still expects action to help. | Maier & Seligman 2016: passivity is the default response to prolonged hardship, and what is learned is control. |
| Relief (REL) | States | Safety being met had no state to lead to. | Sweeny & Vohs 2012: near-miss relief and task-completion relief. |
| Contentment (CNT) | States | Has its own pull, toward keeping things as they are. Reverses the earlier discard of "Satisfaction". | Cordaro and colleagues 2024, read in summary only. Some researchers still doubt it is a separate emotion. |
| Craving (CRV) | States | Without it the Body drive led only to fear. | Judgement. |

All five are provisional. **Despair** was considered and left out, because Futility with Grief or Anxiety produces it. **Loss** now applies to Safety, Competence, Autonomy and Meaning as well as Belonging.

---

## State to move links

106 links. 6 are supported by research and the rest are judgement. Research supports the link from state to move, not the trait condition.

| State | Move | In character for | Toward | Basis |
|---|---|---|---|---|
| Anxiety | Avoid | low RSK or low EMS or low VLT | get out of reach of the threat | research |
| Anxiety | Learn | high CRT or high CTL | find out what the threat is | judgement |
| Anxiety | Hold | high EMS or low ASS | stay still and wait for it to pass | judgement |
| Anxiety | Adapt | high AGR or low DOM | give the threat what it wants | judgement |
| Anxiety | Join | high WRM or high AGR or high EMP | stay close to someone, or protect them | judgement |
| Anxiety | Shape | high CTL or high DOM or high CSC or high RSK | get control of the threat, or face it | judgement |
| Shame | Avoid | low VLT or low RSL | hide the fault | judgement |
| Shame | Learn | high OPN or high CRT | look at what they did wrong | judgement |
| Shame | Hold | low ASS | take it in silence | judgement |
| Shame | Adapt | high AGR or high SIN | change to become acceptable | judgement |
| Shame | Join | high SIN + high VLT | be seen as they are | judgement |
| Shame | Shape | high DOM or low AGR | turn shame into attack or proof | judgement |
| Guilt | Avoid | low CSC or low SIN | not think about the harm | judgement |
| Guilt | Learn | high SIN or high CRT | find out how much harm was done | judgement |
| Guilt | Hold | low ASS | carry it without speaking | judgement |
| Guilt | Adapt | high SIN or high FAI | own up and accept the cost | judgement |
| Guilt | Join | high EMP or high WRM | make it up to whoever was hurt | judgement |
| Guilt | Shape | high CSC or high FAI | put right what was damaged | judgement |
| Loneliness | Avoid | low VLT or low WRM | stop wanting company | judgement |
| Loneliness | Learn | high CRT or high OPN | look for signs of others | judgement |
| Loneliness | Hold | high RSL or high EMS | live with being alone | judgement |
| Loneliness | Adapt | high AGR | become whatever gets them accepted | judgement |
| Loneliness | Join | high WRM or high EXT or high VLT | reach for company, even a thing or a memory | judgement |
| Loneliness | Shape | high ASS or high CSC | make or find company | judgement |
| Anger | Avoid | high AGR or low ASS | leave before it comes out | judgement |
| Anger | Hold | high EMS or high CSC | hold it in | judgement |
| Anger | Shape | high DOM or high ASS or low AGR | go at the obstacle | research |
| Grief | Avoid | low VLT or low RSL | keep the loss out of mind | judgement |
| Grief | Learn | high OPN or high CRT | make sense of the loss | judgement |
| Grief | Hold | anyone | bear the first shock | judgement |
| Grief | Adapt | high RSL or high SIN | accept that it is gone | judgement |
| Grief | Join | high WRM or high SIN | honour what was lost | judgement |
| Grief | Shape | high DOM or low AGR | fight the loss or avenge it | judgement |
| Curiosity | Learn | anyone | find out | judgement |
| Curiosity | Join | high WRM or high EXT | get to know it | judgement |
| Curiosity | Shape | high RSK or high CSC | try it and build on it | judgement |
| Awe | Learn | high CRT or high OPN | understand it | judgement |
| Awe | Hold | anyone | stop and take it in | judgement |
| Awe | Adapt | high AGR or low DOM or high SIN | submit to it | research |
| Awe | Join | high WRM or high SIN | devote themselves to it | judgement |
| Envy | Avoid | low RSL or low ASS | stay away from the comparison | judgement |
| Envy | Learn | high OPN or high CRT | work out how it was done | judgement |
| Envy | Adapt | high OPN | remake themselves in that image | judgement |
| Envy | Shape | high DOM or low AGR | outdo it, take it or spoil it | judgement |
| Jealousy | Avoid | low ASS or low VLT | leave before being left | judgement |
| Jealousy | Learn | high CTL or high CRT | watch for proof | judgement |
| Jealousy | Hold | high EMS or low ASS | say nothing | judgement |
| Jealousy | Join | high WRM or high VLT | hold them closer | judgement |
| Jealousy | Shape | high CTL or high DOM | remove the rival or limit the choice | judgement |
| Flow | Learn | high CRT or high OPN | go deeper | judgement |
| Flow | Join | high WRM or high AGR | do it with or for others | judgement |
| Flow | Shape | anyone | keep working at it | judgement |
| Boredom | Avoid | low CSC or low WRM or high RSK | walk away from what they have | judgement |
| Boredom | Learn | high CRT or high OPN | look for something new | judgement |
| Boredom | Hold | high CSC or high AGR | put up with it | judgement |
| Boredom | Shape | high RSK or low AGR | stir things up | judgement |
| Excitement | Learn | high CRT or high OPN | find out more | judgement |
| Excitement | Hold | low RSK | hold back in case it goes wrong | judgement |
| Excitement | Join | high EXT or high WRM | share it | judgement |
| Excitement | Shape | high RSK or high ASS | go after it | judgement |
| Vulnerability | Avoid | low VLT or low RSK | cover up | judgement |
| Vulnerability | Hold | high VLT or high HUM | stay exposed | judgement |
| Vulnerability | Adapt | high AGR or low DOM | rely on someone stronger | judgement |
| Vulnerability | Join | high SIN + high VLT | let someone in | judgement |
| Vulnerability | Shape | high CTL or high CSC | build protection | judgement |
| Resentment | Avoid | low ASS or low WRM or high RSK | cut them off, or escape | judgement |
| Resentment | Hold | high AGR or low ASS | go on bearing it | judgement |
| Resentment | Shape | high FAI or low AGR or high ASS | resist or get even | judgement |
| Inspiration | Learn | high CRT or high OPN | study it | judgement |
| Inspiration | Adapt | high OPN or high SIN | live differently | judgement |
| Inspiration | Join | high EMP or high WRM | do good by it | judgement |
| Inspiration | Shape | high CSC or high DOM or high RSK | make something | judgement |
| Pride | Hold | low RSK | rest on it | judgement |
| Pride | Join | high EMP or high WRM | pass it on | judgement |
| Pride | Shape | high DOM or high CSC or high RSK | aim higher | judgement |
| Defensiveness | Avoid | high AGR or low VLT | dodge the attack | judgement |
| Defensiveness | Hold | high EMS or high VLT | not rise to it | judgement |
| Defensiveness | Shape | high DOM or high ASS | hit back or justify | judgement |
| Disgust | Avoid | anyone | get it away from them | research |
| Disgust | Learn | high CRT | look closer all the same | judgement |
| Disgust | Hold | high EMS or high CSC | keep it to themselves | judgement |
| Disgust | Shape | high FAI or high DOM | stamp it out | judgement |
| Mortality Salience | Avoid | low VLT or low EMS or low RSK | get out of danger, or not think about death | judgement |
| Mortality Salience | Learn | high OPN or high CRT | look for what it means | judgement |
| Mortality Salience | Hold | high EMS or high VLT | face it quietly | judgement |
| Mortality Salience | Adapt | high SIN or high AGR | repent or change how they live | judgement |
| Mortality Salience | Join | high WRM or high EMP or high SIN | be close to what matters | judgement |
| Mortality Salience | Shape | high CTL or high CSC or high DOM | fight death or leave something behind | judgement |
| Futility | Avoid | low RSL or low CSC | walk away or go numb | judgement |
| Futility | Learn | high CRT | look for the one thing they can change | judgement |
| Futility | Hold | anyone | stop trying | research |
| Futility | Adapt | high OPN or high AGR | make peace with it | judgement |
| Futility | Shape | high RSL or low AGR | defy it anyway | judgement |
| Relief | Avoid | low CSC or high RSK | leave it behind, or drop the promises made in fear | judgement |
| Relief | Learn | high OPN or high CRT | work out how to avoid it next time | research |
| Relief | Hold | anyone | stop and rest | judgement |
| Relief | Join | high WRM or high SIN | give thanks | judgement |
| Relief | Shape | high CSC or high RSK | get moving again | judgement |
| Contentment | Avoid | low RSK | turn down a change | judgement |
| Contentment | Hold | anyone | leave things as they are | judgement |
| Contentment | Join | high WRM or high EXT | enjoy and share it | judgement |
| Contentment | Shape | high CSC | look after and improve it | judgement |
| Craving | Avoid | low RSK | keep out of its reach | judgement |
| Craving | Hold | high CSC or high EMS | go without | judgement |
| Craving | Adapt | low DOM | give in to it | judgement |
| Craving | Shape | high RSK or high DOM or low AGR | go and get it | judgement |

## Feedback from moves

| Move | State | Effect | When | Basis |
|---|---|---|---|---|
| Shape | Futility | suppresses | it works | research |
| Hold | Futility | generates | the hardship is long and they have no control | research |
| Shape | Futility | generates | it fails again and again | judgement |
| Shape | Pride | generates | it works | judgement |
| Learn | Anxiety | suppresses | the threat is understood | judgement |
| Avoid | Anxiety | reinforces | repeated | judgement |
| Join | Loneliness | suppresses | repeated | judgement |
| Adapt | Resentment | generates | it was never freely chosen | judgement |

## References

- Fallon, Rozin & Pliner 1984, PMID 6723447. Abstract read.
- Frijda & Parrott 2011, as cited in Frontiers in Psychology 2014, PMC4040919. Citing passage read.
- Maier & Seligman 2016, PMID 27337390. Abstract read.
- Sweeny & Vohs 2012, PMID 22477104. Abstract read.
- Skinner, Edge, Altman & Sherwood 2003, PMID 12696840. Recommends grouping ways of coping by type of action. Abstract read.
- Rothbaum, Weisz & Snyder 1982. Separates changing the world from changing yourself, which matches Shape and Adapt. Read in summary only.

## Pressures added in 0.3.1

| Pressure | Leads to |
|---|---|
| Betrayal by someone trusted (Belonging, violation) | Anger, Resentment, Grief, Disgust |
| Someone they care about is in danger (Contribution, threat) | Anxiety, Anger |
| A chance to get ahead (Status, activation) | Excitement, Craving, Envy |
| Something they believe in is trampled on (Meaning, violation) | Anger, Disgust |
| Their standing is at risk (Status, threat) | Anger, added to the existing links |

All are judgement.

## Reading a verdict

| Verdict | Meaning |
|---|---|
| In character | The character has a trait that suits the action |
| Not explained | Their traits say nothing that rules it in or out |
| Out of character | Every trait route to the action is contradicted, or the feeling does not lead to it |

Version 0.3.0 treated "not explained" as out of character. That flagged over half the scenes in five classic novels and plays.

## Known gaps, not fixed

- Owning guilt has no proper move. Confession falls under Join, and penance fits nothing.
- Anger has no link to Join or Learn, so burying a brother in defiance or investigating an enemy is flagged.
- One scene holds one action, one target and one beneficiary. Scenes that do two things lose one of them.
- No pressure covers cruelty for pleasure, triumph over an enemy, losing something hard won, or dreading a loss before it happens.
- No state covers hope.

## Test results

See `counterpart_tests.md`.
