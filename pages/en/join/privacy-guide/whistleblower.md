---
title: Taiwan's Whistleblower Protection Act, from a Technical Angle
description: What Taiwan's Public Interest Whistleblower Protection Act covers, the digital traces a disclosure leaves behind, and where anonymous channels fit into a system that requires you to give your name.
---

Whistleblower protection is a question of institutions, and every act of whistleblowing leaves digital traces: message logs, file downloads, login times, office network records. What the law protects is the whistleblower's position after being identified, against dismissal, demotion, and litigation. What anonymity tools address is not being identified during the act itself. The two cover different ground, and neither is complete alone.

This page starts from Taiwan's Public Interest Whistleblower Protection Act (PIWPA), in force since July 2025, covering who and what it protects and where the law does not reach.

!!! info ""

    This page is part of the local legal references for the [Personal Privacy Guide Track](/join/privacy-guide/). What a whistleblower can do to prepare before, during, and after a disclosure is in the handbook's [digital preparation for insider whistleblowers](docs:scenarios/whistleblower/). This is not legal advice. For the operative provisions and their scope, the authority is the Ministry of Justice.

!!! info "Why an international reader might care"

    Taiwan passed its first dedicated whistleblower statute at the end of 2024 and brought it into force in July 2025, well after the EU's Directive 2019/1937 and the UK's Public Interest Disclosure Act. It covers the public sector, state-owned and government-controlled entities, and government contractors, leaving employees of purely private companies outside its protection. Reading which parts Taiwan adopted and which it left out shows what a late-arriving democracy considers politically achievable, and the gap it leaves is precisely where technical anonymity has to carry the weight. That pattern repeats across the region, in jurisdictions with far less legal protection than Taiwan's.

## Two kinds of risk

A whistleblower faces two different risks: the legal consequences of being identified (dismissal, demotion, litigation, criminal liability), and the digital traces that lead to identification (who touched which file on which machine, who contacted whom and when). The first is addressed after the fact through legal remedy. The second has to be handled at the time.

A typical situation: a public sector employee finds their superior has misappropriated grant funds and wants to disclose it. Even with a legal guarantee of confidentiality and protection from dismissal, if they download the evidence on the office network, send it from a work email account, and photograph the screen on a personal phone in the office to send over Telegram, the traces can identify them internally before they ever enter the legal protection process.

This page sits alongside [Protecting your sources as a journalist](docs:scenarios/journalist/) rather than duplicating it. That page covers the receiving end, the tools and workflow a journalist uses. This one covers the whistleblower's own legal position.

## From draft to force

Taiwan's whistleblower protection was long scattered across separate statutes: the duty of obedience in the Civil Service Act read in reverse, witness protection under the Code of Criminal Procedure, sentence reduction under the Anti-Corruption Act, and the tainted witness provisions of the Organized Crime Prevention Act. There was no integrated framework. Transparency International has repeatedly treated a dedicated whistleblower statute as a key integrity indicator, and Taiwan was repeatedly named on it.

The timeline:

- **2019**: the Executive Yuan approved a draft and sent it to the Legislative Yuan, where it lapsed at the end of the session
- **27 December 2024**: the Legislative Yuan passed the Public Interest Whistleblower Protection Act on third reading[^1]
- **22 July 2025**: entry into force, six months after promulgation
- **July 2025**: the Ministry of Justice published draft enforcement rules

This is Taiwan's **first statute dedicated to protecting whistleblowers**. The competent authority is the Ministry of Justice, with a Whistleblower Protection Committee handling protection matters.

## Scope of protection

### Who is covered

PIWPA applies to the **broader public sector**:

- Public sector employees, meaning civil servants in central and local agencies
- Employees of state-owned enterprises
- Enterprises, organizations, and institutions under government control

**Employees of purely private companies are not covered**, though the boundary is less clean than the summaries suggest. The Act reaches contractors and their employees engaged by government agencies, and people providing paid services to state-owned and government-controlled entities, with the second category limited to a narrower list of reportable wrongdoing. Extending it to the private sector proper was debated, including an amendment that would have covered private companies while exempting small and medium enterprises capitalized under NT$100 million. It did not pass. That gap is the largest in the regime, discussed separately below.

### What can be disclosed

Protection covers disclosures of serious unlawful conduct: corruption, malfeasance, serious financial or budgetary illegality, serious waste of public funds, and other criminal conduct in the course of duties. The whistleblower must act in **good faith**, meaning an honest belief that the content is true. Fabrication or reporting known falsehoods falls outside protection.

### Channels, in tiers

PIWPA works through an escalating structure, internal first, then external, then the media:

1. **First tier, internal reporting**: to the employing agency or the agency designated to receive disclosures
2. **Second tier, external reporting**: where the receiving agency **fails to indicate within 20 days whether it accepts the case**, or **fails to notify the outcome of an investigation within 6 months**, the whistleblower may, after an appropriate prompting procedure, disclose under their own name to elected representatives, the media, and civil society organizations

The design reflects the legislature's reservations about going straight outside. In practice, a whistleblower has to complete the internal process and keep a record of the timing before external disclosure becomes lawful.

### Remedies

- **Confidentiality**: the receiving agency and its personnel may not disclose the whistleblower's identity without cause
- **Employment protection**: the employing agency may not dismiss, demote, cut the pay of, or transfer a whistleblower because of the disclosure
- **Criminal liability for breaching confidentiality**: a public servant who does so faces imprisonment of not less than 6 months and not more than 5 years, and may face a fine of up to NT$300,000

### Rewards

Where a disclosure leads to unlawful conduct being established, the whistleblower can receive up to **10% of the fine or confiscated amount**. The incentive borrows from the qui tam design of the US False Claims Act, which allows a person with knowledge to sue on the government's behalf and take a share of the recovery, at a considerably more conservative rate. The US share is typically 15 to 30%.

## Gaps in coverage

- **Employees of purely private companies**: the largest gap, covering ordinary private companies, Taiwan branches of foreign companies, and civil society organizations neither controlled nor funded by government. Contractors working for government agencies are inside the Act, so the line runs between who your employer works for rather than between public and private employment as such
- **Retirees**: the Act protects serving employees, and retrospective protection for disclosure after retirement is not clearly addressed
- **Disclosure inside NGOs**: many advocacy organizations are themselves the subject of disclosures, and internal whistleblowing there has no protection
- **Cross-domain disclosure**: where the content touches national security, military matters, or trade secrets, it runs into the Classified National Security Information Protection Act, the Trade Secrets Act, and the National Intelligence Services Act
- **Anonymous disclosure**: the Act requires disclosure **under one's own name** to enter the protection process. **Fully anonymous disclosure falls outside PIWPA entirely**

That last point matters most for a technical community. Under the current regime in Taiwan, anonymous whistleblowing rests on technical anonymity (Tor, SecureDrop, encrypted email) rather than legal protection. Anonymous disclosure still has value. What it does not have is the law standing next to it, which makes the technology the only line.

## Technical tools outside the law

From the decision to disclose through to sending the material, a whistleblower leaves traces that can be followed back: on the corporate network, on company-issued devices, in messaging metadata, in account and login logs, in cloud service access records, and in the money trail. SecureDrop, Signal, onion intake boxes, PGP-encrypted email, and [Tails](docs:tools/what-is-tails/) each cover part of that ground, and each has a threat model boundary (see [how to build a threat model](docs:basics/threat-model/)). SecureDrop addresses the network in between and leaks inside the news organization, and does nothing about the traces left when the whistleblower downloaded the material on the corporate network. Signal addresses the content being read, while the social graph, the contact with a journalist, remains observable. Tor addresses identification at the IP layer, and does nothing about the writing style, word choices, and metadata left in the documents themselves.

The full list of traces, and what a whistleblower can do before, during, and after the disclosure, is in the handbook's [digital preparation for insider whistleblowers](docs:scenarios/whistleblower/).

## The journalist's side and the lawyer's side

Whistleblowers rarely act alone, and journalists and lawyers are the two nodes that matter:

- **Journalists**: the detailed intake workflow is in [Protecting your sources as a journalist](docs:scenarios/journalist/), covering secure channel deployment, file handling, interview records, and the digital cleanup on both sides after publication
- **Lawyers**: find a firm familiar with whistleblower protection, labour law, and criminal procedure. Taiwanese NGOs that can advise include the Humanistic Education Foundation, the Taiwan Association for Human Rights, and the Citizen Congress Watch. Several take pro bono enquiries with limited capacity, so making contact before acting is worth the effort

## Relevance to the community

Advocating for Tor, Tails, SecureDrop, encrypted messaging, and threat modelling puts the community on the same chain of problems. PIWPA covers the public sector whistleblower's position after identification, and anonymity tools cover the ability to avoid identification during the act, so the two are used together.

The private sector gap is where policy advocacy has room to work. EU Directive 2019/1937 and the UK's Public Interest Disclosure Act both cover the private sector, and the US Sarbanes-Oxley Act covers employees of listed companies and their contractors. Taiwan's next round of amendments is worth tracking. Whistleblower protection is also personal data and identity in a concrete setting, the second of the three layers in [Networked freedom in the Asia-Pacific](/about/internet-freedom/), where a technical community's tools and its policy advocacy meet.

## Sources

- [Public Interest Whistleblower Protection Act, Ministry of Justice](https://mojlaw.moj.gov.tw/LawContent.aspx?LSID=FL104574) (in Chinese)
- [Whistleblower protection bill clears legislative floor](https://focustaiwan.tw/politics/202412270020), Focus Taiwan
- [Q&A on the Public Interest Whistleblower Protection Act, July 2025 edition](https://www.osha.gov.tw/media/nbjnc2ja/%E5%85%AC%E7%9B%8A%E6%8F%AD%E5%BC%8A%E8%80%85%E4%BF%9D%E8%AD%B7%E6%B3%95%E5%95%8F%E7%AD%94%E8%BC%AF.pdf), Occupational Safety and Health Administration (in Chinese)
- [SecureDrop](https://securedrop.org/)
- [EU Directive 2019/1937 on whistleblower protection](https://eur-lex.europa.eu/eli/dir/2019/1937/oj)
- [US Whistleblower Protection Act](https://www.osc.gov/Services/Pages/WPA.aspx)

## Related

- [Protecting your sources as a journalist](docs:scenarios/journalist/) covers the receiving end of the same problem.
- [Digital preparation for insider whistleblowers](docs:scenarios/whistleblower/) is the step-by-step side of this page.
- [How to build a threat model](docs:basics/threat-model/) is where to start when deciding which traces matter in your situation.
- [Why anonymous payments matter](docs:basics/payments-anonymity/) covers the money trail specifically.

[^1]: [Whistleblower protection act passes third reading, public servants who disclose a whistleblower's identity face up to 5 years](https://www.cna.com.tw/news/aipl/202412270281.aspx), Central News Agency (in Chinese).
