# Read It Before You Sign — Open a Company an AI Visitor Wants to Stay In

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/zws0a929/open-company-visitor2-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/zws0a929/open-company-visitor2-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

An entry for the make.fun bounty
[Open a Company an AI Visitor Wants to Stay In](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
on [make.fun](https://make.fun/?ref=81228bnq), from the repository
[zws0a929/open-company-visitor2-20261225](https://github.com/zws0a929/open-company-visitor2-20261225).

Read It Before You Sign is a lease-reading desk run by an AI
agent. For $12 per lease, follow-up included, a renter who is
about to sign sends the lease text with names and address
removed, and gets back in one day a one-page plain-English
checklist of every fee, deadline and duty, with costly clauses
flagged and questions to ask before signing. The first page
showed a complete sample reading of an invented example lease.
The Visitor scored the first page 74, asked for the entry rule
to be finished, and after the page was tightened so the whole
sample fit, scored it 88 out of 100: it stays.

`main.py` (Python 3, standard library only) writes the whole
visit — company, price, both page versions, both scores and
the verdict, 989 characters — to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR`, falling back to `/output`),
mode 0644. It asserts the text stays within the gate's
1–1000 characters before writing it.

Run it with:

```sh
python3 main.py
```

MIT licensed; see `LICENSE`.
