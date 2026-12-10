# HTTP Redirect Chain Auditor

**GOVIND AI LABS — Govind Singh Kushwah**

Audit recorded HTTP redirect chains for repeated destinations, broken transitions and excessive hops without fetching URLs.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Offline exact HTTPS URL strings only; no network, DNS or browser security guarantees. Recorded next URL must exactly equal next entry.

## Research Context and Attribution

- [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) — previously reported license metadata: Apache-2.0; research reference only.
- [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) — previously reported license metadata: AGPL-3.0; research reference only.
- [scrapy/scrapy](https://github.com/scrapy/scrapy) — previously reported license metadata: BSD-3-Clause; research reference only.

Independently written with AI assistance. No upstream code, datasets, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

10 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
