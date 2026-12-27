<!-- Header Hero -->
<p align="center">
  <a href="https://chandureddy-sec.github.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/generated/hero-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/generated/hero-light.svg">
      <img alt="E Chandu Reddy — SOC Analyst (L1) in Hyderabad, building attack-surface tooling and security labs. Evidence highlighted as the step never skipped." src="assets/generated/hero-light.svg" width="100%">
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
      <img alt="Resume PDF" src="assets/generated/btn-resume-light.svg" height="38">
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

> Proof over claims. Every number, bar, and heatmap cell below is pulled directly from GitHub's public API and refreshed automatically every 12 hours by [GitHub Actions](.github/workflows/update-profile.yml).

<table>
  <tr>
    <td width="65%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/generated/activity-dark.svg">
        <source media="(prefers-color-scheme: light)" srcset="assets/generated/activity-light.svg">
        <img alt="Live 12-month GitHub contribution heatmap and public metrics" src="assets/generated/activity-light.svg" width="100%">
      </picture>
    </td>
    <td width="35%" valign="top">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/generated/stack-dark.svg">
        <source media="(prefers-color-scheme: light)" srcset="assets/generated/stack-light.svg">
        <img alt="Code footprint by language across public non-fork repositories" src="assets/generated/stack-light.svg" width="100%">
      </picture>
    </td>
  </tr>
</table>

---

## ◆ Featured Work

Click any card to jump to the repository or live site — or expand the **Interactive Dossiers** below to inspect architecture, stacks, and tradeoffs without leaving this page.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/chandureddy-sec/argus">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-argus-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-argus-light.svg">
          <img alt="Argus — self-hosted attack-surface recon and threat intelligence platform" src="assets/generated/card-argus-light.svg" width="100%">
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/chandureddy-sec/Network-Traffic-Filtering-Intrusion-Detection-System-NTF-IDS-">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-ntf-ids-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-ntf-ids-light.svg">
          <img alt="NTF-IDS — three Python network intrusion detection prototypes" src="assets/generated/card-ntf-ids-light.svg" width="100%">
        </picture>
      </a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://chandureddy-sec.github.io">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-portfolio-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-portfolio-light.svg">
          <img alt="Portfolio Site — warm-stone static cybersecurity portfolio" src="assets/generated/card-portfolio-light.svg" width="100%">
        </picture>
      </a>
    </td>
    <td width="50%" valign="top">
      <a href="#interactive-lab-dossier">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/generated/card-labs-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/generated/card-labs-light.svg">
          <img alt="Local Attack and Defense Labs — Active Directory, Web App, and Android" src="assets/generated/card-labs-light.svg" width="100%">
        </picture>
      </a>
    </td>
  </tr>
</table>

<details>
  <summary><strong>▸ Inspect Argus Architecture</strong> &nbsp;<code>Flagship</code> &nbsp;<code>Go · FastAPI · React/TS</code></summary>
  <br>

  **Argus** combines external attack-surface reconnaissance (**ReconX**) and threat intelligence (**ThreatLens**) behind one authenticated console with TLP clearances, two-factor sign-in (TOTP), SSRF-hardened fetching, and audit logging.

  ```mermaid
  flowchart LR
      ui["Argus Web UI<br/>React 18 · TypeScript"] -->|"/app (session + 2FA)"| api["ThreatLens API<br/>FastAPI · Python 3.12"]
      api --> db[("PostgreSQL")]
      api --> redis[("Redis")]
      api -->|"passive / auth active"| reconx["ReconX Engine<br/>Go CLI + Service"]
      worker["arq Worker<br/>12+ TI Feeds · Scoring"] --> db
      worker --> redis
      worker -->|"SSRF-guarded HTTPS"| feeds["URLhaus · ThreatFox · CISA KEV<br/>NVD · EPSS · ATT&CK · OTX"]
  ```

  - **Built-in intel feeds:** URLhaus, ThreatFox, Feodo Tracker, OpenPhish, Spamhaus DROP, Tor exits, AlienVault OTX, CISA KEV, NVD, EPSS, OSV, and MITRE ATT&amp;CK.
  - **Analyst workflows:** Bulk indicator verification, 0–100 explainable scoring, Sigma/Suricata/YARA/Wazuh detection generation, lookalike domain tracking, dual-admin blocklist enforcement, and cited HTML/PDF products.
  - **Security model:** Passive-first scanning; active scans require admin role + explicit authorization confirmation recorded in the audit log.
  - **Explore:** [Source repository →](https://github.com/chandureddy-sec/argus) · [ReconX docs →](https://github.com/chandureddy-sec/argus/blob/main/docs/RECONX.md) · [Threat model →](https://github.com/chandureddy-sec/argus/blob/main/threatlens/docs/THREAT_MODEL.md)
</details>

<details>
  <summary><strong>▸ Inspect NTF-IDS Prototypes</strong> &nbsp;<code>MIT License</code> &nbsp;<code>Python · Scapy · PyTorch</code></summary>
  <br>

  Three standalone Python experiments exploring network intrusion detection — with limitations documented plainly in the repo README.

  | Prototype | Approach | Interface | Status |
  |---|---|---|---|
  | `NIDS_Pretrained_Demo` | Random Forest (`scikit-learn`) trained on KDD Cup 99 with Scapy live capture / PCAP upload | Flask dashboard + CLI | Runs end to end |
  | `LSTM_LLM_NIDS` | 3-packet window scoring + Gemini verdict explanations stored in SQLite | Streamlit | Pipeline prototype |
  | `DRL_NIDS` | PyTorch LSTM-DQN agent with KMeans-SMOTE, holding DoS &amp; Backdoor out for testing | Streamlit + train/eval scripts | Code complete (needs NF-BoT-IoT CSV) |

  - **Explore:** [Source repository →](https://github.com/chandureddy-sec/Network-Traffic-Filtering-Intrusion-Detection-System-NTF-IDS-)
</details>

<details>
  <summary><strong>▸ Inspect Portfolio Site</strong> &nbsp;<code>Live</code> &nbsp;<code>HTML · CSS · Self-Hosted Fonts</code></summary>
  <br>

  One fast static page styled with the same **warm stone / obsidian slab + signal crimson** design system used across this README. Self-hosted `Onest` and `IBM Plex Mono` fonts, zero analytics trackers, automatic dark/light preference, and a downloadable résumé PDF.

  - **Links:** [Visit site →](https://chandureddy-sec.github.io) · [Download résumé (PDF) →](https://chandureddy-sec.github.io/resume.pdf) · [Source repo →](https://github.com/chandureddy-sec/chandureddy-sec.github.io)
</details>

<a id="interactive-lab-dossier"></a>
<details>
  <summary><strong>▸ Inspect Local Attack &amp; Defense Labs</strong> &nbsp;<code>Active Labs</code> &nbsp;<code>AD · Web · Android</code></summary>
  <br>

  - **Active Directory attack lab:** Windows Server DC, Windows client, and Kali attacker built with deliberate misconfigurations — Kerberoastable accounts, unconstrained delegation, `GenericAll` ACL abuse, delegated GPO, and an ADCS ESC1 template. Used to trace attack paths up to DCSync and write full pentest-style reports.
  - **Web application pentest lab:** DVWA assessments with Burp Suite, SQLMap, and OWASP ZAP covering SQL injection, XSS, and broken authentication, documented with CVSS scoring and remediation steps.
  - **Android pentest lab (GBB):** Kali on Proxmox with ADB, MobSF, JADX, and Burp Suite for static and dynamic APK analysis — insecure storage, exported components, hardcoded secrets, auth and API flaws.
</details>

---

## ▸ Recent Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/recent-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/recent-light.svg">
  <img alt="Latest real commits across public repositories" src="assets/generated/recent-light.svg" width="100%">
</picture>

<details>
  <summary><strong>Open clickable commit verification table</strong></summary>
  <br>

<!-- RECENT_COMMITS_START -->
| Date | Repository | Commit | Message |
|---|---|---|---|
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`158701d`](https://github.com/chandureddy-sec/argus/commit/158701d59333962b7bf03145389738b558986a70) | fix: harden SAST, AED, MISP, ReconX, and worker backoff against post-merge bugs |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`e489ae0`](https://github.com/chandureddy-sec/argus/commit/e489ae0c1f9e5c439688ecb21a36a7d14cdba9c7) | Merge remote-tracking branch 'origin/main' into style/ui-premium |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`3e09c7a`](https://github.com/chandureddy-sec/argus/commit/3e09c7aba736dd1d3f31e9ecfccf7977cf5ed993) | chore(docker): move semgrep venv before app layers with pip timeout/retries for reliable cached… |
| `2026-12-27` | [`argus`](https://github.com/chandureddy-sec/argus) | [`cdc6adb`](https://github.com/chandureddy-sec/argus/commit/cdc6adbdafaa0bbc61698e781720f9dd552fa536) | feat(phases-0-5): add alert retries, scheduled OCSF correlation, detection fixtures & provenanc… |
| `2026-12-23` | [`argus`](https://github.com/chandureddy-sec/argus) | [`89c2dcf`](https://github.com/chandureddy-sec/argus/commit/89c2dcf6aac3d80ce346dfad6fe8d87cd3819e20) | docs(readme): add colourful Argus hero, workflow, and architecture SVGs |
| `2026-12-23` | [`argus`](https://github.com/chandureddy-sec/argus) | [`9910c49`](https://github.com/chandureddy-sec/argus/commit/9910c49b6778f35b8b2b0dfb4c25f980a023b50b) | docs(readme): add bespoke colourful hero, workflow, and architecture SVGs and simplify layout |
| `2026-12-23` | [`argus`](https://github.com/chandureddy-sec/argus) | [`a292992`](https://github.com/chandureddy-sec/argus/commit/a292992d5aef3c134c38f04f963271268bfd6b63) | docs(readme): redesign GitHub README with workflow, architecture, SAST/MISP highlights, and set… |

_Auto-synced on `2026-12-27 18:03 UTC` via GitHub Actions._
<!-- RECENT_COMMITS_END -->

</details>

---

## ◈ How I Work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/generated/process-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/generated/process-light.svg">
  <img alt="SOC 8-step alert workflow and Pentest 10-step assessment workflow, both anchored on Evidence highlighted in crimson." src="assets/generated/process-light.svg" width="100%">
</picture>

<details>
  <summary>Read the steps as plain text</summary>

  - **SOC:** Alert → Context → **Evidence** → Investigate → Correlate → Verdict → Action → Document
  - **Pentest:** Recon → Enumerate → Surface → Vuln → Validate → Exploit → Impact → **Evidence** → Remediate → Report
</details>

The crimson marker is the step I never skip: **evidence**. A finding is only finished when someone else can reproduce it from the record and fix it.

---

## ⊞ Now &amp; Stack

<table>
  <tr>
    <td width="48%" valign="top">
      <h3>Right now</h3>
      <ul>
        <li><strong>SOC Analyst (L1) Intern</strong> at <strong>GBB (Gowra Bits &amp; Bytes)</strong> — triaging EDR and SIEM alerts, inspecting PowerShell and command-line activity, writing tickets and escalating.</li>
        <li>Actively building <strong><a href="https://github.com/chandureddy-sec/argus">Argus</a></strong> — unifying passive/active recon with explainable threat intelligence.</li>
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
          <td><code>EDR / SIEM Triage</code> <code>Log Analysis</code> <code>Wireshark</code> <code>MITRE ATT&amp;CK</code> <code>Sigma</code> <code>Suricata</code> <code>YARA</code></td>
        </tr>
        <tr>
          <td><strong>Engineering</strong></td>
          <td><code>Python</code> <code>Go</code> <code>TypeScript</code> <code>FastAPI</code> <code>React</code> <code>Docker</code> <code>PostgreSQL</code> <code>Redis</code> <code>Scapy</code> <code>Flask</code> <code>Streamlit</code> <code>scikit-learn</code> <code>PyTorch</code> <code>Bash</code> <code>Git</code></td>
        </tr>
        <tr>
          <td><strong>Environments</strong></td>
          <td><code>Kali Linux</code> <code>Windows Server</code> <code>Proxmox</code> <code>VirtualBox</code> <code>VMware</code></td>
        </tr>
        <tr>
          <td><strong>Frameworks</strong></td>
          <td><code>PTES</code> <code>OWASP Testing Guide</code> <code>OWASP Top 10</code> <code>CVSS</code> <code>TLP</code></td>
        </tr>
      </table>
    </td>
  </tr>
</table>

---

<p align="center">
  <sub><strong>Ethics:</strong> I only test systems I own or have written permission to test.</sub><br>
  <sub>Warm stone &amp; obsidian slab theme matched to <a href="https://chandureddy-sec.github.io">chandureddy-sec.github.io</a> · Cards auto-updated via <a href=".github/workflows/update-profile.yml">update-profile.yml</a></sub>
</p>
