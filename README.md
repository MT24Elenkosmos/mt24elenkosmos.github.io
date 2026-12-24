# MT24 Elenkosmos

The home page of MT24: **[mt24elenkosmos.github.io](https://mt24elenkosmos.github.io/)**

*Elenchus* is the Greek practice of testing a claim by questioning it. *Kosmos* is the ordered world. This site is the front door to five branches, each with a way to check it.

| Branch | Where it lives |
| --- | --- |
| **MT24 Learning** | [Knowledge Sprint Series](https://mt24learning.github.io/knowledge-sprint-series/) |
| **MT24 Lab** | [Animated episodes](https://mt24learning.github.io/knowledge-sprint-series/lab/) |
| **MT24 Apps** | [Public Sector Automation](https://mt24learning.github.io/public-sector-automation/), [Touch POS](https://mt24learning.github.io/offline-touch-pos/), [Anesis](https://mt24learning.github.io/anesis/), [Eutaxia](https://mt24learning.github.io/eutaxia/), [Grapheion](https://mt24learning.github.io/grapheion/) |
| **MT24 Signature** | [The two signatures and how to check them](https://mt24elenkosmos.github.io/signature/), from [MT24 PKI](https://github.com/MT24Learning/mt24-pki) |
| **MT24 Ethos** | [Mohammed Tahri and his certificates](https://mt24elenkosmos.github.io/ethos/) |

## Adding a certificate

1. Add it to `tools/certificates.json`. If its issuer has no public check, put the PDF in `assets/certificates/`.
2. Run `python3 tools/build_ethos.py`, which writes `ethos/index.html` and pictures each new PDF.

## Rights

The code is under the [MIT License](LICENSE). The MT24 and Elenkosmos names, the logos, the portrait and the texts are © 2026 Mohammed Tahri, all rights reserved. The certificates belong to their issuers and are shown as proof of completion. The fonts keep their own [licence](assets/fonts/OFL.txt).
