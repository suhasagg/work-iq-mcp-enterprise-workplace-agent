# Threat Model
Protect employee identity, tenant boundaries, email/chat/file content, mutation authority, approval integrity and audit.
Threats: prompt injection from mail/docs/chats, confused deputy, cross-tenant access, malicious links/content, approval substitution, excessive retrieval, data exfiltration, tool/schema poisoning, duplicate sends/events and poisoned memory.
Controls: Entra/user permissions, tenant Work IQ policy, independent app gateway, path policy, mutation approval, DLP, provenance, bounded retrieval, idempotency/reconciliation and immutable audit.
