<!-- Header Hero -->
<p align="center">
  <a href="https://chandureddy-sec.github.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/hero-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/generated/hero-light.svg">
      <img alt="E Chandu Reddy — SOC Analyst (L1) in Hyderabad, building Argus and security labs. Evidence highlighted as the step never skipped." src="assets/generated/hero-dark.svg" width="100%">
    </picture>
  </a>
</p>

<!-- Primary Action Bar -->
<p align="center">
  <a href="https://chandureddy-sec.github.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/btn-portfolio-dark.svg">
      <img alt="Portfolio" src="assets/generated/btn-portfolio-light.svg" height="38">
    </picture>
  </a>&nbsp;&nbsp;
  <a href="https://github.com/chandureddy-sec/argus">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/btn-argus-dark.svg">
      <img alt="Argus" src="assets/generated/btn-argus-light.svg" height="38">
    </picture>
  </a>&nbsp;&nbsp;
  <a href="https://www.linkedin.com/in/chandureddy-sec">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/btn-linkedin-dark.svg">
      <img alt="LinkedIn" src="assets/generated/btn-linkedin-light.svg" height="38">
    </picture>
  </a>&nbsp;&nbsp;
  <a href="https://chandureddy-sec.github.io/resume.pdf">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/btn-resume-dark.svg">
      <img alt="Résumé PDF" src="assets/generated/btn-resume-light.svg" height="38">
    </picture>
  </a>&nbsp;&nbsp;
  <a href="mailto:chandureddyeddala@gmail.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/btn-email-dark.svg">
      <img alt="Email" src="assets/generated/btn-email-light.svg" height="38">
    </picture>
  </a>
</p>

<p align="center">
  <sub>
    <a href="#-live-telemetry">Live Telemetry</a> &nbsp;·&nbsp;
    <a href="#-featured-work">Featured Work</a> &nbsp;·&nbsp;
    <a href="#-recent-activity">Recent Commits</a> &nbsp;·&nbsp;
    <a href="#-how-i-work">Methodology</a> &nbsp;·&nbsp;
    <a href="#-now--stack">Now &amp; Stack</a>
  </sub>
</p>

---

## ● Live Telemetry

> Proof over claims. Every number, bar, and heatmap cell below is pulled directly from GitHub's public API and refreshed every 12 hours by [GitHub Actions](.github/workflows/update-profile.yml) — zero third-party widget servers.

<table>
  <tr>
    <td width="65%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
        <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-light.svg">
        <img alt="Live 12-month GitHub contribution heatmap and public metrics" src="assets/generated/activity-dark.svg" width="100%">
      </picture>
    </td>
    <td width="35%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/generated/stack-dark.svg">
        <source media="(prefers-color-scheme: light)" srcset="assets/generated/stack-light.svg">
        <img alt="Code footprint by language across public non-fork repositories" src="assets/generated/stack-dark.svg" width="100%">
      </picture>
    </td>
  </tr>
</table>

---

## ◆ Featured Work

Click any card to open the repository or live site — or expand the **Interactive Dossiers** below to inspect architecture, security design, and lab scope right here.

<p align="center">
  <a href="https://github.com/chandureddy-sec/argus">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-argus-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-argus-light.svg">
      <img alt="Argus — self-hosted VAPT, SAST, Threat Intel, MISP 3.0 and OCSF SIEM platform" src="assets/generated/card-argus-dark.svg" width="100%">
    </picture>
  </a>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://chandureddy-sec.github.io">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-portfolio-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-portfolio-light.svg">
          <img alt="Portfolio Site — warm-stone static cybersecurity portfolio" src="assets/generated/card-portfolio-dark.svg" width="100%">
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="#interactive-lab-dossier">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-labs-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-labs-light.svg">
          <img alt="Local Attack and Defense Labs — Active Directory, Web App, and Android" src="assets/generated/card-labs-dark.svg" width="100%">
        </picture>
      </a>
    </td>
  </tr>
</table>

<details>
  <summary><strong>▸ Inspect Argus Architecture</strong> &nbsp;<code>Flagship</code> &nbsp;<code>Go · Python 3.12 · React 18 · Docker</code></summary>
  <br>

  **Argus** is a self-hosted security command center uniting five core workflows in one hardened Docker stack (non-root, `read_only: true`, SSRF-guarded, TLP 2.0, TOTP 2FA):

  ```mermaid
  flowchart LR
      ui["Argus Web UI<br/>React 18 · TS"] -->|"/app (2FA + RBAC)"| api["ThreatLens API<br/>FastAPI · SAST"]
      api --> db[("PostgreSQL 16")]
      api --> redis[("Redis 7")]
      api -->|"passive / auth active"| reconx["ReconX Engine<br/>Go 1.26"]
      worker["arq Worker<br/>20+ Feeds · OCSF SIEM"] --> db
      worker --> redis
      api -.->|"overlay"| sonar["SonarQube"]
      api -.->|"overlay"| misp["MISP v3.0"]
  ```

  - **Attack Surface (VAPT):** Passive OSINT recon, drift monitors, lookalike domain tracking, and authorized active scans.
  - **Unified SAST Studio:** Runs **Semgrep**, **Trivy**, and **SonarQube** with deduplication, persistent scan history, baseline diff, **SARIF 2.1.0** export, and **CycloneDX SBOM**.
  - **Threat Intel &amp; MISP 3.0:** 20+ feeds (CISA KEV, NVD, OSV, ATT&amp;CK, abuse.ch, OTX), 0–100 explainable scoring, TAXII 2.1 &amp; MISP sync.
  - **SIEM &amp; Response:** OCSF event normalization, Syslog/DLQ, sliding-window correlation, Sigma/Suricata/YARA/Wazuh rules, evidence-backed cases &amp; dual-admin blocklists.
  - **Explore:** [Source repository →](https://github.com/chandureddy-sec/argus) · [ReconX docs →](https://github.com/chandureddy-sec/argus/blob/main/docs/RECONX.md) · [Threat model →](https://github.com/chandureddy-sec/argus/blob/main/threatlens/docs/THREAT_MODEL.md)
</details>

<details>
  <summary><strong>▸ Inspect Portfolio Site</strong> &nbsp;<code>Live</code> &nbsp;<code>HTML · CSS · Zero Trackers</code></summary>
  <br>

  One fast static page with self-hosted `Onest` and `IBM Plex Mono` fonts, zero analytics trackers, automatic dark/light preference, interactive endpoint-triage walkthrough, and a downloadable résumé PDF.

  - **Links:** [Visit live site →](https://chandureddy-sec.github.io) · [Download résumé (PDF) →](https://chandureddy-sec.github.io/resume.pdf) · [Source repo →](https://github.com/chandureddy-sec/chandureddy-sec.github.io)
</details>

<a id="interactive-lab-dossier"></a>
<details>
  <summary><strong>▸ Inspect Local Attack &amp; Defense Labs</strong> &nbsp;<code>Active Labs</code> &nbsp;<code>AD · Web · Android</code></summary>
  <br>

  - **Active Directory attack lab:** Windows Server DC, Windows client, and Kali attacker with deliberate misconfigurations — Kerberoastable accounts, unconstrained delegation, `GenericAll` ACL abuse, delegated GPO, and an ADCS ESC1 template. Used to trace attack paths up to DCSync and write full pentest-style reports.
  - **Web application pentest lab:** DVWA assessments with Burp Suite, SQLMap, and OWASP ZAP covering SQL injection, XSS, and broken authentication, documented with CVSS scoring and remediation steps.
  - **Android pentest lab (GBB):** Kali on Proxmox with ADB, MobSF, JADX, and Burp Suite for static and dynamic APK analysis — insecure storage, exported components, hardcoded secrets, auth and API flaws.
</details>

---

## ▸ Recent Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/recent-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/recent-light.svg">
  <img alt="Latest real commits across public repositories" src="assets/generated/recent-dark.svg" width="100%">
</picture>

<details>
  <summary><strong>Open clickable commit verification table</strong></summary>
  <br>

<!-- RECENT_COMMITS_START -->
| Date | Repository | Commit | Message |
|---|---|---|---|
| `2026-12-29` | [`portfolio`](https://github.com/chandureddy-sec/chandureddy-sec.github.io) | [`ed73425`](https://github.com/chandureddy-sec/chandureddy-sec.github.io/commit/ed734251027d852c9656e21e11254b76ebd94943) | docs(readme): add animated Obsidian Slate README hero and craft strip |
| `2026-12-29` | [`argus`](https://github.com/chandureddy-sec/argus) | [`28e6c3b`](https://github.com/chandureddy-sec/argus/commit/28e6c3b8a32fb727b569579dcc1279c0553e1caf) | docs(readme): add animated SVG hero/workflow/architecture and sync SAST capabilities |
| `2026-12-29` | [`profile`](https://github.com/chandureddy-sec/chandureddy-sec) | [`c816c04`](https://github.com/chandureddy-sec/chandureddy-sec/commit/c816c046af8e8a619beafe841a32dd10f4f36ffe) | feat(profile): upgrade to animated Obsidian Slate theme and remove NTF-IDS card |
| `2026-12-28` | [`argus`](https://github.com/chandureddy-sec/argus) | [`d949b1b`](https://github.com/chandureddy-sec/argus/commit/d949b1b285f1dd7feee377fb528d0a53c9a328f5) | feat(sast): add persistent scan history, baseline diff, SARIF 2.1.0 export, and CycloneDX SBOM |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`158701d`](https://github.com/chandureddy-sec/argus/commit/158701d59333962b7bf03145389738b558986a70) | fix: harden SAST, AED, MISP, ReconX, and worker backoff against post-merge bugs |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`e489ae0`](https://github.com/chandureddy-sec/argus/commit/e489ae0c1f9e5c439688ecb21a36a7d14cdba9c7) | Merge remote-tracking branch 'origin/main' into style/ui-premium |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`3e09c7a`](https://github.com/chandureddy-sec/argus/commit/3e09c7aba736dd1d3f31e9ecfccf7977cf5ed993) | chore(docker): move semgrep venv before app layers with pip timeout/retries for reliable cached… |

_Auto-synced on `2026-12-29 19:55 UTC` via GitHub Actions._
<!-- RECENT_COMMITS_END -->

</details>

---

## ◈ How I Work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/process-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/process-light.svg">
  <img alt="SOC 8-step alert workflow and Pentest 10-step assessment workflow, both anchored on Evidence highlighted in rose." src="assets/generated/process-dark.svg" width="100%">
</picture>

<details>
  <summary>Read the steps as plain text</summary>

  - **SOC:** Alert → Context → **Evidence** → Investigate → Correlate → Verdict → Action → Document
  - **Pentest:** Recon → Enumerate → Surface → Vuln → Validate → Exploit → Impact → **Evidence** → Remediate → Report
</details>

The rose marker is the step I never skip: **evidence**. A finding is only finished when someone else can reproduce it from the record and fix it.

---

## ⊞ Now &amp; Stack

<table>
  <tr>
    <td width="48%" valign="top">
      <h3>Right now</h3>
      <ul>
        <li><strong>SOC Analyst (L1) Intern</strong> at <strong>GBB (Gowra Bits &amp; Bytes)</strong> — triaging EDR and SIEM alerts, inspecting PowerShell and command-line activity, writing tickets and escalating.</li>
        <li>Actively building <strong><a href="https://github.com/chandureddy-sec/argus">Argus</a></strong> — unifying VAPT, SAST, threat intelligence, and OCSF SIEM in one self-hosted stack.</li>
        <li>Certification roadmap: working toward <strong>eJPT → PNPT → OSCP</strong> <em>(none earned yet)</em>.</li>
      </ul>
      <h3>Background</h3>
      <ul>
        <li><strong>B.Tech in Cybersecurity</strong> — SVCE Tirupati (2022–2026, CGPA 8.04)</li>
        <li><strong>Ethical Hacking &amp; Pentest Diploma</strong> — Craw Security, Hyderabad (2026)</li>
        <li><strong>Ethical Hacking Hackathon</strong> — Supraja Technologies (2025), live VAPT + report</li>
        <li><strong>Google Cybersecurity Certificate</strong> (Coursera)</li>
      </ul>
    </td>
    <td width="52%" valign="top">
      <h3>Toolbox</h3>
      <table>
        <tr>
          <td><strong>Offensive / Testing</strong></td>
          <td><code>Burp Suite</code> <code>SQLMap</code> <code>OWASP ZAP</code> <code>Nmap</code> <code>Nessus</code> <code>Metasploit</code> <code>BloodHound</code> <code>Hashcat</code> <code>John</code> <code>MobSF</code> <code>JADX</code> <code>ADB</code></td>
        </tr>
        <tr>
          <td><strong>Detection &amp; SOC</strong></td>
          <td><code>EDR / SIEM Triage</code> <code>OCSF</code> <code>MISP</code> <code>Wireshark</code> <code>MITRE ATT&amp;CK</code> <code>Sigma</code> <code>Suricata</code> <code>YARA</code></td>
        </tr>
        <tr>
          <td><strong>SAST &amp; AppSec</strong></td>
          <td><code>Semgrep</code> <code>Trivy</code> <code>SonarQube</code> <code>SARIF 2.1.0</code> <code>CycloneDX SBOM</code></td>
        </tr>
        <tr>
          <td><strong>Engineering</strong></td>
          <td><code>Python</code> <code>Go</code> <code>TypeScript</code> <code>FastAPI</code> <code>React</code> <code>Docker</code> <code>PostgreSQL</code> <code>Redis</code> <code>Bash</code> <code>Git</code></td>
        </tr>
        <tr>
          <td><strong>Environments</strong></td>
          <td><code>Kali Linux</code> <code>Windows Server</code> <code>Proxmox</code> <code>VirtualBox</code> <code>VMware</code></td>
        </tr>
      </table>
    </td>
  </tr>
</table>

---

<p align="center">
  <sub><strong>Ethics:</strong> I only test systems I own or have written permission to test.</sub><br>
  <sub>Unified Obsidian Slate theme across all repositories · Telemetry auto-updated via <a href=".github/workflows/update-profile.yml">update-profile.yml</a></sub>
</p>
