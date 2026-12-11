# CivicLens retirement — 11 December 2026

The owner requested removal of CivicLens locally and in the cloud. Its Kargo Project/Namespace, Warehouse and production Stage are removed so this repository cannot promote or recreate the retired product. Other product directories remain unchanged. The corresponding application and infrastructure definitions are retired in `tesserix/tesserix-k8s`.

The original project manifests were captured privately on the owner's workstation in `/Users/samyakrout/Desktop/samyak-work/projects/new-repos/co-parenting/.local/retirement/civiclens-2026-12-11/kargo-before-retirement.tar.gz`. Git history also retains them.

Validation: the two retirement regression tests failed before removal and passed afterward. Full `python -m unittest discover -s tests` ran 42 tests: 34 passed, with eight pre-existing errors in `test_growthbook_delivery` because referenced Helivanta promotion/stage files do not exist in the base commit. This change does not modify those files or tests. `git diff --check` passed.

GCP project `tesseracthub-480811` lists no clusters for the available authorized account; the historical production GKE endpoint times out. This commit records desired state, not verified live pruning or erasure of database/identity/secret data. Preserve shared infrastructure and backups; see the infrastructure repository's retirement record for acceptance gaps.
