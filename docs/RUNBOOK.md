# Runbook
Work IQ unavailable: preserve run, retry safe reads with Retry-After, never bypass governance.
401/403: do not broaden scopes; verify identity, consent and tenant policy.
429: honor Retry-After and reduce concurrency.
Mutation unknown outcome: reconcile Microsoft 365 state before retry.
Poisoned content: quarantine from memory, retain provenance, rerun verification.
