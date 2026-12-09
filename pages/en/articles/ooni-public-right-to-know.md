---
title: OONI Measurements as Evidence in Courtrooms and Newsrooms
description: A summary of the Tor Project's spotlight on OONI, on how its measurements became evidence in Kenya's High Court and Tanzania's Twitter/X case and how Meduza invited readers to try OONI tools, with a reading of the same workflow across the Sinophone Asia-Pacific.
date: 2026-07-26
---

A blocked website usually looks like a broken one, which makes censorship hard to prove. OONI's open measurements turn those failures into a record that courts, newsrooms and researchers can cite, and the cases below show where that record has already been put to use.

<figure markdown="span">
    <a href="https://assets.anoni.net/www/articles/ooni-public-right-to-know-lead-5016e984.png">
        <img src="https://assets.anoni.net/www/articles/ooni-public-right-to-know-lead-5016e984.png"
            alt="Visual header for the Tor Project 'Defending the free internet' spotlight series, featuring OONI" class="shot">
    </a>
    <figcaption>Image source: <a target="_blank" href="https://blog.torproject.org/Defending-the-right-to-know/">Tor Project Blog</a>.</figcaption>
</figure>

## The Original Post

The Tor Project published [Defending the public's right to know](https://blog.torproject.org/Defending-the-right-to-know/) by pavel on 12 May 2026, as part of its series on defending the free internet. This page summarises it and adds a reading for the Sinophone Asia-Pacific, which the original does not cover. The Chinese versions of this page carry a full translation.

[OONI](https://ooni.org/) — the Open Observatory for Network Interference, born out of the Tor Project — turns internet censorship into a measurable, verifiable, and actionable public record. Since 2012 the dataset has accumulated billions of measurements across 245 countries and territories, contributed by anyone running [OONI Probe](https://ooni.org/install/) on their networks. The methodology combines [open measurement specifications](https://github.com/ooni/spec/tree/master/nettests), peer review, expert feedback, and comparison against control measurements, so that "this is censored" claims can be tested rather than asserted.

The examples in the post fall into three patterns:

- **Newsrooms as public educators**: Russian exile outlet [Meduza](https://meduza.io/en) [published an article in 2025 introducing OONI tools](https://meduza.io/cards/tsenzury-v-runete-vse-bolshe-kak-mozhno-otslezhivat-blokirovki) and inviting readers to try them — censorship measurement as public education, not just reportable subject matter.
- **Expert-opinion evidence in public-interest litigation**: At the High Court of Kenya, OONI produced [a detailed research report](https://blog.bake.co.ke/wp-content/uploads/2025/05/HCCHRPET.276.2025-ICJ-v-CA-Internet-Shutdown-Case.pdf) documenting Telegram blocking during the 2023 and 2024 KCSE national exams. [The petition was filed by a coalition](https://blog.bake.co.ke/2025/05/14/bake-6-other-organizations-challenge-internet-shutdowns-in-kenya-in-landmark-public-interest-case/) including BAKE, ICJ Kenya, Paradigm Initiative, the Kenya Union of Journalists, Katiba Institute, the Law Society of Kenya, and CIPESA.
- **Regional precedent that travels**: Following the Kenya case, lawyers in Tanzania reached out to OONI for data on the local blocking of Twitter/X, prompting [a research report](https://ooni.org/post/2025-tanzania-blocked-twitter/) that supported their legal challenge.

The original also covers OONI Explorer's [thematic pages](https://ooni.org/post/2025-ooni-explorer-thematic-censorship-pages/) and individual findings — [Zawia3 in Egypt](https://explorer.ooni.org/findings/99431807200), [12 news websites in Jordan](https://explorer.ooni.org/findings/101531332700), [The Wire in India](https://explorer.ooni.org/findings/667455800) during the conflict with Pakistan — and presents open documentation as the basis for collective response.

## The Same Workflow Across the Sinophone Asia-Pacific

The Tor Project's examples come from Kenya, Tanzania, Egypt, Jordan, India, and Russian exile media. The same documentation logic — open measurement, peer-reviewed methodology, public dataset, expert-opinion reporting — applies across the Sinophone Asia-Pacific, but the legal-advocacy environments diverge sharply.

- **Mainland China**: OONI Probe users continuously upload measurements from Chinese networks, producing one of the most consistent public records of Great Firewall behavior — blocks of social media, news outlets, messaging apps, and circumvention tools. The legal path Kenya demonstrates is largely unavailable inside mainland China itself. The documentation matters as evidence in international forums, academic research, and reporting by overseas media. Running OONI Probe in mainland China carries political risk for individuals, which is part of why coverage is uneven across ASNs.
- **Hong Kong**: Since 2020, blocks of overseas Hong Kong–related news sites, civic-organization sites, and circumvention infrastructure have surfaced repeatedly. OONI measurements provide third-party verifiable records, useful for international advocacy reports, human rights documentation, and journalism by exile media.
- **Taiwan**: The anoni.net community maintains an [ASN coverage analysis for OONI data in Taiwan](/projects/asn-coverage/asn-diversity/), surfacing which Taiwanese ISPs and mobile carriers have measurement coverage and which remain blind spots. Taiwan does not face Great Firewall–style blocking, but ISP-level disruptions, undersea cable incidents, and election-period anomalies all benefit from continuous independent measurement. The Kenya expert-opinion workflow is also directly applicable to public-interest litigation in Taiwan's functioning court system.
- **Singapore and Malaysia**: Targeted blocks of specific news sites and political content periodically appear and are documented by OONI's regional measurements. Local press-freedom and digital-rights organizations have used these measurements in advocacy reports.
- **Macau**: Less independently studied than Hong Kong, but the regulatory environment increasingly mirrors mainland practice. Independent measurement matters as a benchmark for tracking change over time.
- **Overseas Sinophone users**: Cross-border circumvention work, anti-censorship reporting, and human rights documentation rely on OONI's data when sourcing claims about specific blocks. Kenya's expert-opinion model offers a template for how technical research organizations can serve legal proceedings in jurisdictions with functioning courts.

The reach of OONI's open data is uneven across the Sinophone region. Closing that gap depends on more users — across more ASNs — running OONI Probe, and on more cross-disciplinary collaboration between journalists, researchers, lawyers, and civil society organizations.

## What You Can Do

- **General readers**: [Install OONI Probe](https://ooni.org/install/) and run a measurement to put your network on the public record. If you notice a website you visit hasn't been tested, submit it through OONI's [test list editor](https://test-lists.ooni.org/login).
- **Researchers and technical communities**: Compare your network or testbed against existing ASN coverage gaps, evaluate which measurements you can add, and package the results as minimal, repeatable artifacts that others can cite.
- **Journalists, editors, and human rights lawyers**: When reporting on or litigating blocks in mainland China, Hong Kong, Myanmar, Vietnam, or other Sinophone-adjacent jurisdictions, [OONI Explorer](https://explorer.ooni.org/) measurement charts, findings reports, and full research reports are publicly citable evidence. For public-interest litigation, Kenya's case shows the workflow for requesting an expert opinion report from OONI.

## Related Reading

- [Internet Freedom](/about/internet-freedom/): why the broader internet freedom frame matters for measurement infrastructure
- [Tor relay lookup for AI assistants](/projects/onionoo-mcp/): a related tool the anoni.net community runs for Tor network observation
- [Financial Intermediaries as Censors in the Sinophone Asia-Pacific](/articles/financial-censorship/): the same pairing of a global source with a regional reading, applied to financial censorship
