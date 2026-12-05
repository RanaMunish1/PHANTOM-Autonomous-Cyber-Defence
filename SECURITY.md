# Security model and safe operation

- Use only on systems and telemetry sources you own or are authorised to monitor.
- The included collector emits synthetic events and does not scan or probe networks.
- No exploit, persistence, credential collection, stealth, or destructive response functionality is included.
- Alerts are advisory. Human review is required before any operational response.
- Do not expose the development database or API to the public internet.
- Replace development passwords, add authentication/TLS, and conduct a threat model before deployment beyond a local lab.
