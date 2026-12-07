# Module: privacy

## Goal

Basic compliance with Indonesia's Personal Data Protection Law (UU No. 27 Tahun 2022, "UU PDP"), as visible in code.

## Note

This module's report is not legal advice. Put this line at the top of the report: "Note: this is a technical check, not legal advice. Consult a legal professional on UU PDP compliance." (Indonesian: "Catatan: ini pemeriksaan teknis, bukan nasihat hukum. Konsultasikan kepatuhan UU PDP dengan ahli hukum.")

## Relevance

Skip if the project does not store or process personal data (static site with no forms, a library). Personal data: name, email, phone, address, national ID (NIK), date of birth, photo, location, health data, financial data, children's data, biometrics.

## Tiers

- **Required:** 1, 5, 7.
- **If the feature exists:** 2, 3, 4 (user accounts), 6 (admin/internal tools), 8 (third-party integrations).
- **Later:** privacy policy documentation.

## Checklist

1. **Personal data inventory.** Tables and columns holding personal data, with schema paths. Flag specific data (health, biometrics, financial, children, criminal records) because it needs more protection.
2. **Legal basis and consent.** A consent checkbox that is not pre-checked, a privacy policy link, a record of consent time.
3. **Retention.** Rules to delete or anonymize old data (cleanup jobs, soft delete with a time limit).
4. **Data subject rights.** Features or procedures for access, correction, export, and deletion of account data.
5. **Mask personal data in logs.** Logs do not write full emails, NIK, phone numbers, or tokens. Look for `log(`, `Log::`, `console.log(`, `logger.` with user objects or request bodies.
6. **Limited internal access.** Admin/internal tools do not show all personal data to all staff; roles and an access audit log exist.
7. **Encrypt sensitive data.** NIK, bank account numbers, health data encrypted in the database. Transport over HTTPS. (Merge with `security.md` item 38.)
8. **Transfers to third parties.** Personal data sent to analytics, email providers, AI APIs, payment gateways. Name the service and fields sent. Transfers abroad must be noted.

## See also

- Encryption and logs: `security.md` items 38 and 43.
- Backing up personal data: `infra.md`.
