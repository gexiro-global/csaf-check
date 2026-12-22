# Security and trust evidence

This page is an evidence index, not a certification. The evidence does not prove the project is vulnerability-free, does not establish a SLSA level, and does not imply OpenSSF affiliation or endorsement. Tool output describes observed posture; it is not proof of compromise or absence of compromise.

- [Security policy](../SECURITY.md) and [threat model](../THREAT_MODEL.md)
- [Contribution process](../CONTRIBUTING.md), [governance](../GOVERNANCE.md), [maintainers](../MAINTAINERS.md) and [support](../SUPPORT.md)
- CI tests both the no-validator degradation path and the packaged wheel with the real JavaScript validator.
- CodeQL, dependency review, Dependabot and OpenSSF Scorecard are configured in `.github/`.
- Third-party actions are pinned to immutable commit SHAs with version comments.

Live OpenSSF Scorecard results for the default branch are published on the [official Scorecard viewer](https://scorecard.dev/viewer/?uri=github.com/gexiro-global/csaf-check). Automated Scorecard output is point-in-time posture evidence, not a certification. OpenSSF Best Practices Passing status is recorded at [project #18532](https://www.bestpractices.dev/projects/18532). `.bestpractices.json` contains earlier OSPS Baseline automation drafts only; it is not an OSPS Baseline claim.
