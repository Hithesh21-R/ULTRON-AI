
# Security Policy — ULTRON AI

## Overview

Security and privacy are important aspects of the
ULTRON AI Windows deployment project.

This document outlines security recommendations,
known limitations and responsible disclosure.

## Security Recommendations

- Store API keys in environment variables.
- Never hardcode passwords or access tokens.
- Restrict local services to localhost.
- Enable API authentication.
- Validate user inputs.
- Keep software dependencies updated.
- Review third-party package vulnerabilities.
- Use trusted AI model providers.

## Network Security

| Service | Port | Recommended Access |
|---|---|---|
| OmniRoute | 20128 | Localhost |
| ULTRON Backend | 8000 | Localhost |
| Frontend | 5173 | Localhost |
| Ollama | 11434 | Localhost |

Avoid exposing these ports to the public internet.

## Data Privacy

- Obtain consent before recording audio.
- Avoid storing sensitive conversations.
- Never publish private user information.
- Review cloud provider privacy policies.
- Use local inference for sensitive prompts.

## Known Security Limitations

- Cloud inference requires external connectivity.
- API authentication requires proper configuration.
- Third-party dependencies may contain vulnerabilities.
- Diagnostic scripts require further security testing.
- A formal security audit has not been performed.

## Responsible Disclosure

If you discover a security vulnerability, please
contact the repository maintainer privately.

Do not publicly disclose credentials, sensitive
information or exploitable vulnerability details.

## Future Security Improvements

- Automated vulnerability scanning.
- Dependency security monitoring.
- Enhanced API authentication.
- Secure credential management.
- Security logging and monitoring.
- Permission-based AI tool execution.

## Maintainer

Hithesh Raj

Computer Science and Engineering (Cyber Security)

This policy covers the Windows deployment project.
Upstream vulnerabilities should be reported to
the respective original project maintainers.
