# Free & Open-Source Network Monitoring Tools

*A curated field guide — December 2026*

You don't need a six-figure monitoring contract to know what your network is doing. You need the right free tools, deployed with intent, and the discipline to act on what they tell you. After twenty-plus years of building and running networks — from small shops to global fleets — these are the open-source tools I point other network engineers to when the budget is zero and the requirement is real visibility. Every tool below has a genuinely free edition or license, verified against the project's own site or repository. Two of them are in my own toolkit; the rest are presented on their merits, not as personal endorsements.

---

## Full Monitoring Platforms

### Zabbix
An enterprise-class monitoring platform that covers servers, network gear, VMs, applications, services, and cloud resources from one system, with agents, SNMP, and distributed proxies for multi-site deployments. It's the heavyweight of the free platforms and scales about as far as you're willing to engineer it.
- **License / free basis:** GPLv2 — the whole product is free; only commercial support costs money.
- **Link:** https://www.zabbix.com/documentation/4.0/en/manual/introduction/about
- **Field note:** Best when you want one system of record for a large, mixed estate. Budget time for templates and tuning — it rewards the effort and punishes neglect.

### LibreNMS
A community-built, SNMP-based network monitoring system with aggressive auto-discovery across Cisco, Juniper, Arista, and most anything else that answers SNMP. It graphs ports, tracks BGP/OSPF state, and handles alerting without a commercial edition lurking behind it — there isn't one.
- **License / free basis:** GPLv3 — fully free, no paid tier.
- **Link:** https://github.com/librenms/librenms
- **Field note:** The fastest path from "nothing" to per-port visibility on a network you just inherited. If the gear speaks SNMP, LibreNMS will find it and start graphing before lunch.

### Nagios Core
The original open-source monitoring engine: a scheduler that runs plugin checks against hosts and services and notifies you on state changes. Thousands of community plugins exist for almost anything with an IP address. The web interface is dated and configuration is text files — and it has outlived most of its critics.
- **License / free basis:** GPLv2 — 100% free, no node or service limits. (Nagios XI is the separate commercial product.)
- **Link:** https://www.nagios.org/projects/nagios-core/
- **Field note:** Choose it when you want a simple, scriptable check engine you fully control, and your team is comfortable living in config files.

### Icinga
A monitoring platform that grew out of the Nagios lineage into a modern system with a proper configuration DSL, a REST API, built-in clustering for distributed setups, and a clean web interface (Icinga Web). Good fit for multi-site environments where checks need to run close to the equipment.
- **License / free basis:** GPL (v2 historically; GPLv3 in current releases) — free to use; the vendor sells subscriptions for enterprise-distro packages and support.
- **Link:** https://icinga.com/get-started/download/
- **Field note:** Think of it as Nagios re-engineered for distributed operations. Note that official packages for RHEL/SLES sit behind a repository subscription — Debian/Ubuntu users won't notice.

### Checkmk Raw Edition
A full monitoring platform built around automatic service discovery: point it at a host and it finds and configures the relevant checks itself, with roughly 2,000 check plug-ins and sensible pre-set thresholds. The Raw Edition uses the Nagios core and is the community build of a commercial product line.
- **License / free basis:** GPLv2 — Raw Edition is free and 100% open source, with no host limits.
- **Link:** https://docs.checkmk.com/2.2.0/en/intro_setup.html
- **Field note:** The least hand-holding required of any platform here. If your team is small and the estate is big, the auto-discovery alone justifies the evaluation.

### Observium Community
A low-maintenance, auto-discovering network monitoring platform with a polished interface, strong on device health, port statistics, and inventory-style visibility across network hardware. The Community edition is the free build; Professional and Enterprise are paid subscriptions.
- **License / free basis:** Free Community edition under the QPL open-source license (simplified form), unlimited devices/ports/sensors — but released only about twice a year, and alerting is limited compared to the paid editions.
- **Link:** https://www.observium.org
- **Field note:** Excellent read-only visibility for a small, non-critical network or a lab. If alerting is a hard requirement, LibreNMS (its community fork) is usually the better free answer.

---

## Metrics & Dashboards

### Prometheus *(in my toolkit)*
A metrics collection and alerting system built around a time-series database: it scrapes HTTP endpoints on an interval, stores samples with label-based dimensionality, and queries them with PromQL. With exporters like `snmp_exporter` and `blackbox_exporter`, it covers network gear and reachability probing, not just applications.
- **License / free basis:** Apache License 2.0 — completely free, a CNCF graduated project; there is no paid edition of the server.
- **Link:** https://github.com/prometheus/prometheus
- **Field note:** The right core for a modern, metrics-first stack. Plan for retention up front — local storage is single-node, so long-term history means adding a remote-storage backend.

### Grafana *(in my toolkit)*
The dashboard layer: it queries Prometheus, SNMP-backed stores, SQL databases, log systems, and dozens of other sources and puts them on shared, templated dashboards with unified alerting. It stores no telemetry itself — it's the pane of glass, not the engine.
- **License / free basis:** AGPL-3.0 — the open-source edition is free to self-host; Enterprise and Cloud are the paid offerings.
- **Link:** https://github.com/grafana/grafana
- **Field note:** Whatever you collect with, you will probably present with Grafana. Provision dashboards as code from day one and you'll thank yourself at the first rebuild.

---

## Latency & Reachability

### SmokePing
A latency logging, graphing, and alerting daemon that probes targets continuously (ICMP, DNS, HTTP, and more) and renders its signature "smoke" graphs — showing the distribution of round-trip times, so jitter and packet loss are visible at a glance instead of hiding inside an average.
- **License / free basis:** GPLv2 or later — free software, no commercial tier.
- **Link:** https://github.com/oetiker/SmokePing
- **Field note:** Twenty years old and still the clearest free answer to "was the circuit actually bad yesterday afternoon?" Keep a long history — its value in an ISP dispute is the graph from three Tuesdays ago.

---

## Flow & Traffic Analysis

### ntopng (Community Edition)
A web-based traffic analysis and flow collection application: feed it a mirror port or NetFlow/sFlow/IPFIX and it shows hosts, flows, top talkers, and Layer-7 application breakdown via nDPI, in real time and historically.
- **License / free basis:** GPLv3 — the Community edition is free and open source; Pro and Enterprise editions add features and capacity.
- **Link:** https://www.ntop.org/products/traffic-analysis/ntopng/
- **Field note:** The quickest way to answer "what is actually using the WAN link?" Community edition is sized for smaller networks; large flow volumes are where the paid tiers start to matter.

### FastNetMon Community
A high-performance DDoS detection sensor that ingests NetFlow, sFlow, IPFIX, or mirrored traffic, detects volumetric attacks in seconds, and can react — notify, run a script, or trigger a BGP blackhole/FlowSpec announcement through a routing daemon.
- **License / free basis:** GPLv2 — the Community edition is free; the Advanced edition is commercial.
- **Link:** https://github.com/pavel-odintsov/fastnetmon/
- **Field note:** Built for operators who own their edge. If you run BGP and have an upstream willing to honor blackholes, this is real mitigation, not just detection — but it's CLI-only, so expect to build your own reporting around it.

---

## Packet & Network Security Monitoring

### Wireshark
The standard packet analyzer: captures traffic and dissects hundreds of protocols field by field, with display filters that let you isolate one conversation out of a million packets. TShark provides the same dissection from the command line for headless work.
- **License / free basis:** GPLv2 or later — free and open source, maintained by the Wireshark Foundation.
- **Link:** https://www.wireshark.org/
- **Field note:** Not a monitoring platform — it's the microscope you reach for when the platform says something is wrong and you need ground truth. Learn display filters; that's where the leverage is.

### Zeek
A network security monitor that sits passively on a link and turns traffic into compact, high-fidelity logs — connections, DNS, HTTP, SSL/TLS, files — rather than raw packets. It's a programmable analysis framework, so detections can be scripted to your environment.
- **License / free basis:** BSD 3-Clause — free with virtually no restrictions.
- **Link:** https://github.com/zeek/zeek
- **Field note:** Where Wireshark is the microscope, Zeek is the flight recorder. Its logs are the first thing you'll want when security asks "what did that host talk to last week?"

---

## Logs

### Graylog Open
A centralized log management platform that collects syslog, GELF, and Beats inputs, processes them through pipelines and streams, and provides search, dashboards, and basic alerting. For network teams, it's the natural home for firewall, router, and switch logs that otherwise die on the devices.
- **License / free basis:** Free with no ingest volume cap — but note the license precisely: Graylog Open is source-available under the SSPL, which is not an OSI-approved open-source license. Free for internal use; read the license before offering anything built on it as a service. Enterprise and Security editions are commercial.
- **Link:** https://github.com/graylog2/graylog2-server
- **Field note:** You run three pieces — Graylog, MongoDB, and an OpenSearch/Data Node backend — so it's a platform commitment, not a weekend install. The payoff is searchable network logs with retention you control.

---

## How I'd Choose

**Small shop, one or two engineers:** Don't build a stack, pick a platform. Start with **LibreNMS** if the estate is mostly network gear — discovery does the heavy lifting — or **Checkmk Raw** if servers and applications are in scope too. Add **SmokePing** on day one for the WAN circuits; it costs nothing and settles arguments. Grow into **Prometheus + Grafana** only when you start asking questions the platform can't answer.

**Large fleet, dedicated NOC:** Go metrics-first: **Prometheus** for collection and alerting, **Grafana** for every dashboard, and **Zabbix** where you need agent-based checks, proxies across sites, and a traditional monitoring system of record. Put **ntopng** on the flow collectors, **FastNetMon** at the edge if you carry DDoS risk, and **Zeek** on the taps feeding security. Centralize device logs in **Graylog Open** (or the log system you already run) so an incident review can move from alert, to flow, to packet, to log without changing tools.

The tool is never the hard part. The hard part is a short list of things you actually watch, thresholds a human chose on purpose, and alerts that mean something when they fire. Pick the stack you'll maintain, and maintain it.

---

*Licenses and editions verified against project sites and repositories, December 2026. Vendors change terms — re-check before a production commitment.*
