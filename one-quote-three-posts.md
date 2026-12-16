# One quote, three posts

*Yash · OSINT field notes · A fictional audio investigation*

Three posts about an evening show all say “800.” A fourth says “520.” At first glance, it looks like 280 people went missing from the count. Before trying to explain the gap, I wanted to know what each number counted and how many people actually supplied it.

I used a fictional festival and synthetic speech so anyone can repeat the comparison. The original clips are short enough to check by ear.

## Listen past the cut

Clip B carries the caption “800 people attended.” Here’s what the voice says.

> We issued eight hundred passes for the evening show.

In A, the same voice continues.

> We are still waiting on the gate count.

That next sentence changes my reading of the headline. Someone can collect a pass and stay home. Even if exactly 800 people attended, the clip would still be insufficient support for that caption.

## Why I compared the files twice

I started with a whole-file SHA-256 digest. B and C produced the same digest. A produced a different one, as expected for a longer recording. That left a question the file hashes could never answer on their own. Was the short clip inside the longer one?

These WAVs store each sample as two bytes. I searched for the shorter clip’s audio bytes in the longer stream, skipping any match that began halfway through a sample. The first matching sample was number 63,742, counting from zero. Dividing by 22,050 samples per second puts it 2.891 seconds into A.

| Comparison | Result |
| --- | --- |
| A against B | Exact audio match from 2.891 to 6.219 seconds in A |
| A against C | Same interval |
| B against C | Identical audio and matching whole-file hashes |

Three posts gave me one recorded statement about passes. The match alone can’t tell me who published first or whether anyone deliberately changed the meaning.

## The number I left out

D reports 520 scans at the east gate by 8 pm. I left the apparent difference of 280 out of the findings. Subtraction would assume that each issued pass represented one visitor, that everyone used that gate, and that the count was final. The recordings establish none of those things.

To answer the original question, I’d ask for a final count across all gates and the rule used to handle repeat entries.

## Try breaking the method

Run `python3 review.py --check` in the project, then inspect `test_modified_sample` in `test_review.py`. The test flips one bit of a copy in memory. The exact match disappears even though a listener might hear no change. That’s why I’d review a negative result carefully before calling two recordings independent.

The habit I want to keep is simple. Whenever a number appears in a headline, write down the noun that followed it in the recording.

*Disclosure — This is a controlled exercise with synthetic speech and invented captions. AI assisted with the scripts, tests, analysis and writing.*
