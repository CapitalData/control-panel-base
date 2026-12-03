# Open-source deployment and starter packages

**Status: proposed action plan, not an available distribution.** Owners and
release dates below are suggested roles and sequencing, not commitments.

## Goal and recommendation

Make the Control Panel a configurable, self-hosted starting point for basic
digital-enablement tools and user-created applications. A small public core
should work without company credentials or private repositories. Users should
be able to select optional tools, customize their panel, and contribute
improvements back upstream.

Recommend a **public core plus optional, independently licensed packages**:

1. Release a reviewed Control Panel core and a small example app.
2. Provide an operator-managed Docker Compose deployment with optional profiles,
   plus a documented source/virtual-environment development path.
3. Keep real customer data, business integrations, secrets, and unapproved
   packages private. Install or configure optional apps separately.
4. Once the basic release is secure and supportable, consider a guided catalog
   and lifecycle management. Do not start with automatic container management.

This is a plan, not a claim that profiles, package installation, access
controls, containers, or any of the starter packages below currently exist.

## What exists today

- `apps_config.yaml` defines Python tools, Dash apps,
  panel groups, and personas; paths currently resolve relative to the parent
  of the Control Panel directory. The loader reads that file next to the app
  and does not currently implement a separate package manifest.
- `controlpanel_app.py` starts local subprocesses and
  exposes process controls and logs. Its debug setting defaults to enabled.
  The existing persona selection filters the UI; it is **not** an authorization
  boundary. A browser or direct request must not be trusted to enforce roles.
- `requirements.txt` combines panel dependencies with
  several integration and documentation dependencies. A minimal core and
  separately installable app dependencies still need to be established.
- This checkout does not contain a Control Panel Dockerfile, Compose
  distribution, or root `LICENSE`, `CONTRIBUTING.md`, or `SECURITY.md`.
  The existing production workflow refers to a different directory layout and
  its deployment steps are placeholders; it is not evidence of a deployable
  Control Panel.
- Apps and shared code are owned by separate repositories or packages, and
  may have different access, licensing, and dependency requirements. A
  working internal checkout is not proof that its submodules are public or
  redistributable.

## Release options

| Path | Advantages | Costs and constraints |
| --- | --- | --- |
| **Public core + optional packages (recommended)** | Small clean public surface; independent releases; contributors can fork the core and submit PRs | Requires an explicit extension contract, compatibility testing, and license/provenance review |
| **Sanitized public meta-repository** | Familiar multi-repo development and pinned revisions | Every included repository, revision, URL, history, asset, and license must be reviewed; private submodules cannot be required for a clean public checkout |
| **NOMAD-style managed appliance later** | Guided catalog, installation and updates for non-developers | Larger maintenance and privilege boundary; orchestration, upgrades, recovery, authorization, and supply-chain controls must be designed first |
| **Link-only portal** | Smallest initial deployment; external apps are installed and administered independently | Panel cannot manage their lifecycle; each app still needs its own security and support |

Do not make an existing internal repository public merely by adding
`.gitignore`: that does not remove previously committed data or credentials.
Choose between a reviewed history and a new curated public repository after an
owner-led privacy, provenance, and licensing review. A new repository can still
accept upstream contributions via forks and pull requests; do not rewrite any
existing shared history without explicit approval.

## Proposed starter packages

These are **package designs**, not installable profiles. The names in
backticks refer to current registry IDs where noted. External alternatives are
independently operated products, not bundled dependencies. For each package,
the release team must verify source availability, licenses, versions, security,
dependency compatibility, and redistribution rights before publication.

### 1. Essentials: public core

- **Audience / outcome:** a new user can open a panel and launch a safe sample
  application without configuring a commercial account.
- **Proposed contents:** Control Panel, documentation, a tiny synthetic-data
  example app, an empty custom-app slot, and only the core dependencies.
- **Prerequisites:** supported Python or container runtime; no real data,
  credentials, external service, or network connection after installation.
- **Data / validation:** disposable sample data only. On a clean machine,
  install, launch the panel and sample, stop both, restart, and verify state
  and error messages. These are acceptance criteria, not verified support.
- **Gate:** server-side admin authorization and the security baseline below;
  verify the sample app's own exposure and license.

### 2. Learn: training and documentation

- **Audience / outcome:** self-hosted learning material and an introduction
  to building a custom app.
- **Proposed contents:** Essentials plus `learning-platform`; consider an
  independently deployed documentation service. `docs-server` is currently
  registered against a meta-repository path and is not a standalone package.
- **Prerequisites:** review Learning Platform and course-content licenses,
  download rights, user-data handling, and offline behavior. No course or
  content is included by default until approved.
- **Data / validation:** synthetic course and sample quiz; start the app,
  complete a lesson, and restart without importing private data. Confirm
  backup and restore if progress is persisted.
- **Alternative:** [Kolibri](https://learningequality.org/kolibri/) as a
  separately evaluated learning service; its licensing and content terms must
  be checked independently.

### 3. Private AI: local or trusted-host assistant

- **Audience / outcome:** a user connects to an explicitly chosen local model
  service and chats without requiring a hosted AI account.
- **Proposed contents:** Essentials plus `ollama-llm` and `ollama-chat`;
  `phoenix-arize` is optional and disabled by default.
- **Prerequisites:** separate model runtime and model download, or a separately
  configured compatible endpoint. Resource needs depend on the selected model;
  measure CPU, memory, disk, and GPU requirements before documenting a minimum.
- **Data / validation:** warn that prompts, traces, and model downloads may
  contain or transmit sensitive information. Verify endpoint identity, local
  connectivity, failure reporting, disabled-by-default tracing, and a synthetic
  prompt. No claim of offline operation until tested.
- **Gate:** authentication, network controls, model and dependency licenses,
  and a clear retention/deletion policy.

### 4. Daily Work: basic productivity

- **Audience / outcome:** a starter workspace for notes and checklists.
- **Proposed contents:** Essentials plus `daily-use-aggregator`, subject to a
  dependency and privacy review. Email triage and `data-capture-email-server`
  are separate opt-ins, not prerequisites for a basic workspace.
- **Prerequisites:** identify which linked services need separate installation,
  network access, credentials, or licenses; provide a no-credential sample mode.
- **Data / validation:** create a synthetic note, back it up and restore it;
  document where local files live. Email is enabled only after a deliberate
  credential and access setup.
- **Alternative:** evaluate [Flatnotes](https://github.com/dullage/flatnotes)
  as a separate notes service rather than claiming it is already integrated.

### 5. Finance integration: private/opt-in candidate

- **Audience / outcome:** internal operators integrate invoice and finance
  workflows; **not part of the initial public core**.
- **Candidate registry IDs:** `finance-tracker`, `invoice-tool`,
  `invoice-parser`, and `qb-invoice-sync`; select independently rather than
  requiring every integration.
- **Prerequisites:** explicit approvals for source and shared-package
  provenance and licensing; separate Google/QuickBooks credentials and test
  accounts; server-side user isolation; documented external-service costs and
  dependencies. A sibling `acd_shared` package has outstanding publication
  and license/provenance gates.
- **Data / validation:** synthetic invoices only, least-privilege credentials,
  test-mode external integrations, authorization tests, backup/restore, and
  explicit user approval for writes. Never ship real invoices, tokens, notebook
  outputs, or account exports.

### 6. Custom App Developer: contribution starter

- **Audience / outcome:** a developer creates a small app, registers it in the
  panel, and can propose reusable improvements upstream.
- **Proposed contents:** Essentials plus a documented minimal app scaffold,
  registry entry example, test fixture, and contribution guide.
- **Prerequisites:** only reviewed app code and approved dependencies. Clearly
  distinguish a trusted local app from an untrusted third-party container or
  script; registration is permission to execute code, not a sandbox.
- **Validation:** from a clean checkout, create an example app, register it,
  launch and stop it, verify port collisions and error reporting, then submit
  its general-purpose changes through a fork and pull request. Custom data and
  secrets remain local and untracked.

## Ordered action plan and release gates

| Phase | Suggested owner | Work | Exit criteria |
| --- | --- | --- | --- |
| 0. Approve scope | Product owner + maintainers | Choose the public core, supported platforms, ownership, package inclusion, project name, and release model. Inventory apps, data, assets, dependencies, and submodule visibility. | Written public/private inventory and a named maintainer for each public component. |
| 1. Resolve publication risks | Security + legal/owners | Rotate any exposed credentials; review current tree, historical commits, notebook outputs, logs, images, archives, and releases. Assess each component's license and provenance, including `acd_shared` and bundled course data. Define a private vulnerability-reporting contact. | Owners approve licenses, data removal, access and disclosure plan; no known active exposed secrets in the proposed release. Secret scanning is a control, not proof of cleanliness. |
| 2. Define extension contract | Core maintainer | Split core dependencies from app dependencies. Specify versioned app metadata, paths, lifecycle, readiness, error reporting, configuration and persistent data. Define whether third-party apps use links, local processes, or containers; reject ambiguous or unsafe paths. | A sample app can be registered, started and stopped in tests; invalid IDs, paths and port conflicts produce explicit errors. Core does not require private repos. |
| 3. Establish secure deployment | Security + core maintainers | Define admin/operator/user permissions; enforce them on the server for every callback and API, including subprocess controls, logs, app routes, and configuration. Default to loopback, debug off, no public proxy or tunnels. Document TLS, sessions, CSRF, secrets, secure logging, rate limits, backups, and recovery. | Automated negative tests show unauthenticated and unauthorized users cannot start/stop apps, access logs, or invoke app callbacks directly. Each packaged app has its own enforced access boundary; HTTPS alone is not authorization. |
| 4. Deliver Essentials | Release maintainer | Produce a versioned, reproducible source release and an operator-managed Compose deployment; pin dependencies/images by approved version or digest, provide health checks and volumes, and publish supported-platform instructions. | Clean-install tests on each explicitly supported platform: launch sample, stop/restart, backup/restore, upgrade and rollback; verify no developer-machine paths or credentials are needed. |
| 5. Pilot optional packages | Package maintainers | Implement Learn, Private AI, Daily Work, and custom-app scaffold individually after their prerequisites pass. Keep Finance private/opt-in until approved. Record package-specific data paths, resource requirements, privileges, network behavior, and licensing. | Each package passes clean install, optional-service failure, authorization, backup/restore and uninstall-with-data-preservation tests. Disabled packages start no services. |
| 6. Open source and maintain | Project owner + maintainers | Add approved license files, `CONTRIBUTING.md`, `SECURITY.md`, code of conduct, release notes, issue/PR templates, CI, dependency and secret scanning, and a support policy. Decide on a public roadmap and issue triage. | Public release is independently installable, documented, versioned, and reviewed; an outside contributor can open a PR without internal credentials. |
| 7. Evaluate managed catalog | Core + security maintainers | Only after earlier gates, evaluate guided setup, a curated app catalog, updates, and resource checks. | Threat model and independent review cover installation, image trust, rollback, access, failure and recovery before enabling any automatic lifecycle control. |

### Security and distribution decisions

- A persona or hidden card is not access control. Protect the panel **and**
  each app; an authenticated reverse proxy alone does not make downstream
  services safe if they remain reachable directly.
- The panel can execute programs and expose logs. Treat admin access as
  privileged. Do not allow arbitrary user-supplied commands, mounts, images,
  ports, or environment variables without an explicit trusted-admin workflow.
- Do not mount the host Docker socket into the public panel as a shortcut.
  Docker daemon access can amount to host-level control. Prefer operator-run
  Compose first; any later privileged helper needs a separate threat model,
  narrow API, isolation, auditing, and independent review.
- Separate immutable application releases from user configuration, encrypted
  secrets, and persistent data. Define backup, restore, upgrades, rollback and
  uninstall behavior before exposing update controls.
- Prefer private networking or a VPN for initial deployments; production
  internet exposure requires authenticated TLS, access controls, and a
  deployment-specific review. Disabling debug is necessary but not sufficient.
- Review all planned defaults, telemetry, network calls, and error messages.
  No API token, notebook output, or customer data belongs in releases or logs.

## Contributions and upstream flow

Use the reviewed public core as the upstream project. A worker or public
contributor forks it, develops a focused feature branch, runs documented tests,
and submits a pull request. Maintainers review security, license provenance,
documentation, and compatibility before merging. Downstream installations keep
their configuration, secrets, and proprietary apps separate; sync core changes
from upstream rather than copying the whole meta-repository. Contributions
that span submodules need independent repository revisions and an intentional
meta-repo pointer update.

## Reference log

Reviewed 2026-12-03. Links are references and do not imply endorsement,
integration, or permission to redistribute third-party content.

| Resource | What to use or investigate | Important limits |
| --- | --- | --- |
| [Project N.O.M.A.D. repository](https://github.com/crosstalk-solutions/project-nomad) | Command Center, setup experience, optional app catalog, offline-oriented tools, contribution and security documents | Its README says it has no authentication and is not designed for direct internet exposure. Its Apache-2.0 license does not decide the Control Panel's license. |
| [N.O.M.A.D. Compose template](https://raw.githubusercontent.com/Crosstalk-Solutions/project-nomad/main/install/management_compose.yaml) | Study health checks, persistent storage, logging and optional services | It mounts the Docker socket and includes privileged host-facing mechanisms; do not copy this trust model into the public panel. |
| [Docker Compose profiles](https://docs.docker.com/compose/how-tos/profiles/) | Potential way to activate independently reviewed optional services | Profiles select services, not permissions or an application package manager. Nothing in this repo implements them yet. |
| [Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https) | Candidate TLS reverse proxy for a separately secured deployment | TLS is not authentication; public certificates and local trust have different prerequisites. |
| [GitHub fork upstream setup](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/configuring-a-remote-repository-for-a-fork) | Fork/upstream synchronization for contributions | A fork alone does not sanitize an internal repository or grant access to private submodules. |
| [GitHub secret scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) | Detection and response for exposed credentials | Rotate exposed credentials; scans do not replace manual review or make Git history safe automatically. |
| [GitHub community health guidance](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/adding-a-code-of-conduct-to-your-project) | Community conduct, maintainership and governance | Adopt policies only with a real enforcement and reporting process. |
