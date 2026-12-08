---
title: Post-Quantum Cryptography
description: The NIST standards ML-KEM, ML-DSA, and SLH-DSA, the harvest-now-decrypt-later threat model, the late-2026 lattice research and NSA statement, and how far browsers, cloud providers, messaging protocols, Tor, WireGuard, SSH, and financial regulators in the region have got with migration.
date: 2026-05-01
---

Post-quantum cryptography (PQC) turns on three questions: whether today's public-key cryptography will be broken by quantum computers within the next decade, when that happens, and which algorithms to migrate first. A quantum computer large enough to break RSA and elliptic curves in practice does not exist yet, but an attacker can store ciphertext now and decrypt it once one does, so migration cannot wait for that day. NIST has published the first post-quantum standards, and browsers, TLS libraries, and the Signal Protocol have been adopting them.

New lattice results found by an AI model, followed by a statement from the US National Security Agency (NSA), spread the idea in late 2026 that "AI can break encryption." Nothing public shows a practical break of any encryption in use today. What the two events changed is the pace of migration and the weight given to hybrid schemes (see [The November 2026 lattice research and the NSA statement](#lattice-2026)).

## Harvest now, decrypt later

Harvest now, decrypt later (HNDL) is the main motivation for the migration. An attacker records encrypted traffic today and stores it, then, once a large quantum computer is available, uses Shor's algorithm (which factors large numbers and computes discrete logarithms efficiently on a quantum computer) to break the key exchange and recover everything recorded.

The risk is highest in these cases:

- **Data with long-lived value**: government secrets, medical records, commercial intelligence, and long-term identifiers such as national identity and passport numbers
- **Attackers with storage capacity**: state intelligence agencies, with the NSA's Bluffdale data centre and Chinese intelligence services long assumed to be collecting this kind of material
- **Ciphertext that cannot be recalled**: once recorded, traffic sent today cannot be re-encrypted, and the risk of future decryption stays with it

Personal real-time chat and short-lived session tokens lose their value quickly, so their HNDL risk is low. Bank KYC documents, medical imaging, and a human rights worker's interview records carry high risk.

NIST's IR 8547, published as an initial public draft in November 2024 and finalized on October 27, 2026, deprecates the old public-key algorithms after 2030 and disallows them after 2035[^1]. The coordinated roadmap EU member states published in June 2025 asks for high-risk use cases to be migrated by the end of 2030 and everything else by the end of 2035[^2]. The NSA's CNSA 2.0 sets deadlines of 2030 and 2033 depending on the type of system, with national security systems as a whole due by 2035[^3]. The UK's National Cyber Security Centre (NCSC) sets 2028 for discovery, 2031 for the highest-priority migration, and 2035 for completion, and in December 2026 it urged organizations again to work toward 2031[^4][^5]. New deployments should be planning a PQC path now.

<ol class="tl" aria-label="Post-quantum migration timeline">
  <li><span class="tl-when">2022-10</span><span class="tl-b"><span class="tl-t">Cloudflare</span><span class="tl-d">Sites served through Cloudflare support hybrid post-quantum key agreement by default, then using the Kyber draft</span></span></li>
  <li><span class="tl-when">2023</span><span class="tl-b"><span class="tl-t">Signal PQXDH</span><span class="tl-d">Post-quantum key encapsulation added to the key agreement that starts a conversation</span></span></li>
  <li><span class="tl-when">2024-03</span><span class="tl-b"><span class="tl-t">iMessage PQ3</span><span class="tl-d">iOS 17.4 adds a post-quantum algorithm to message key exchange</span></span></li>
  <li><span class="tl-when">2024-08</span><span class="tl-b"><span class="tl-t">NIST FIPS 203, 204, 205</span><span class="tl-d">ML-KEM, ML-DSA and SLH-DSA become final standards</span></span></li>
  <li><span class="tl-when">2024-11</span><span class="tl-b"><span class="tl-t">Chrome 131</span><span class="tl-d">Switches to the standardized X25519MLKEM768</span></span></li>
  <li><span class="tl-when">2025-04</span><span class="tl-b"><span class="tl-t">OpenSSH 10.0</span><span class="tl-d">mlkem768x25519-sha256 becomes the default</span></span></li>
  <li><span class="tl-when">2025-09</span><span class="tl-b"><span class="tl-t">Apple's 26 releases</span><span class="tl-d">TLS 1.3 offers X25519MLKEM768 by default, and Safari picks it up</span></span></li>
  <li><span class="tl-when">2025-10</span><span class="tl-b"><span class="tl-t">Signal SPQR</span><span class="tl-d">Key updates during a conversation become quantum-resistant too</span></span></li>
  <li><span class="tl-when">2026-06</span><span class="tl-b"><span class="tl-t">Taiwan FSC guidance</span><span class="tl-d">Financial-sector migration guidance in three phases</span></span></li>
  <li><span class="tl-when">2026-10</span><span class="tl-b"><span class="tl-t">NIST IR 8547 final</span><span class="tl-d">Legacy public-key algorithms deprecated after 2030 and disallowed after 2035</span></span></li>
  <li><span class="tl-when">2026-11</span><span class="tl-b"><span class="tl-t">New lattice results</span><span class="tl-d">Anthropic publishes four lattice papers found by an AI model, assessed as having no practical impact on ML-KEM or ML-DSA</span></span></li>
  <li><span class="tl-when">2026-12</span><span class="tl-b"><span class="tl-t">NSA statement</span><span class="tl-d">National security systems told to accelerate migration immediately, Cloudflare moves its fully post-quantum target up to 2027, Tailscale 1.106 adds a hybrid handshake, Chrome announces it will stop trusting P-256 CA keys from 15 March 2027</span></span></li>
  <li><span class="tl-when">2030</span><span class="tl-b"><span class="tl-t">Legacy algorithms deprecated</span><span class="tl-d">The deprecation year set in NIST IR 8547; the HKMA also targets 2030 for bank readiness</span></span></li>
  <li><span class="tl-when">2035</span><span class="tl-b"><span class="tl-t">Legacy algorithms disallowed</span><span class="tl-d">The cut-off set in NIST IR 8547, and the end of the long-term phase in Taiwan's FSC guidance, which puts high-risk systems first</span></span></li>
</ol>

## The three 2024 NIST standards

NIST opened its PQC standardization process in 2016, selected the first algorithms in 2022, and published three final standards, FIPS 203, 204, and 205, in August 2024.

### ML-KEM (FIPS 203), key encapsulation

- Module-Lattice-based Key Encapsulation Mechanism, resting on lattice problems, which quantum computers also find hard
- Derived from CRYSTALS-Kyber
- Replaces RSA-OAEP and ECDH for key exchange in TLS, SSH, and encrypted messaging
- Public keys run 800 bytes at ML-KEM-512, 1,184 bytes at ML-KEM-768, and 1,568 bytes at ML-KEM-1024, all larger than X25519's 32 bytes. Packets grow slightly with no noticeable effect on ordinary connection speed, and the operations are fast and amenable to hardware acceleration

### ML-DSA (FIPS 204), digital signatures

- Module-Lattice-based Digital Signature Algorithm, derived from CRYSTALS-Dilithium
- Replaces RSA-PSS and ECDSA in certificates, software signing, and blockchains
- Signatures run roughly 2.4 to 4.6 KB depending on security level, against ECDSA's 64 bytes

### SLH-DSA (FIPS 205), hash-based signatures

- Stateless Hash-based Digital Signature Algorithm, derived from SPHINCS+
- A fallback for ML-DSA, with security resting only on the collision resistance of hash functions, the most conservative assumption available
- Signatures are large, roughly 8 to 50 KB depending on parameter set, and signing is slow, which suits long-lived certificates rather than high-frequency signing

NIST's fourth round continued evaluating code-based algorithms, and in March 2025 selected HQC as a backup KEM to ML-KEM, with the final standard expected in 2027[^6][^7]. The only isogeny-based candidate, SIKE, was broken and withdrawn in 2022. In the near term, ML-KEM with ML-DSA is what the industry deploys.

## The November 2026 lattice research and the NSA statement { #lattice-2026 }

ML-KEM and ML-DSA both rest on problems over structured (module) lattices. New theoretical results on these problems appeared in November 2026. They have no practical impact on deployed systems, but they make the case for hybrid schemes more concrete.

On 30 November 2026, Anthropic published four lattice cryptography papers whose results were found by an internal research Claude model, with the proofs formalized in Lean[^8]. One of them gives a quantum algorithm against structured lattices that is asymptotically faster than known methods. Cryptographers who received the results in advance published an assessment as the Cryptography Incident Review Group (CIRG). They concluded that the attack needs vastly more computation than the best previously known attacks, and that even the smallest parameter sets, ML-KEM-512 and ML-DSA-44, remain far out of practical reach[^9]. ML-KEM and ML-DSA fix the polynomial degree at 256 and raise security levels by increasing the rank, which falls outside the range the new algorithm speeds up. The other three papers prove new connections between lattice problems and raise confidence in unstructured lattices.

CIRG made four recommendations: continue the transition to post-quantum cryptography, choose the highest NIST security level each application can support, prefer hybrids that combine schemes with different mathematical foundations, and design systems so that individual schemes can be replaced quickly. Cloudflare's assessment is likewise that the research is purely theoretical and does not affect the security of deployed cryptosystems[^10].

On 2 December 2026, the NSA advised owners, operators, and vendors of national security systems to immediately accelerate their transition to post-quantum cryptography. It cited discoveries that frontier AI companies had disclosed privately and that affect some cryptography in use, alongside existing concerns about quantum computing[^11]. The statement named no affected algorithms, and a joint statement from the NSA, CISA, and the White House Office of the National Cyber Director (ONCD) says the advances "do not present an immediate and widespread threat"[^12]. On 5 December 2026, a joint statement from Anthropic and OpenAI said the discoveries the NSA referred to are separate weaknesses their researchers found while testing unreleased models, unrelated to the lattice papers above and not affecting the post-quantum standards[^13].

Cryptographer Filippo Valsorda reads the inventory checklist attached to the NSA advisory, which asks for elliptic curves other than P-384 and P-521 to be flagged, as a sign that 256-bit elliptic curves (P-256 and X25519/Ed25519) are likely broken by a classical attack or weaker than previously thought, and recommends dropping 256-bit elliptic-curve key exchange as soon as possible[^14]. Bitsight reads the same list differently, as an inventory checklist rather than a claim that any of those curves are broken[^15]. The NSA has confirmed neither reading. If Valsorda's reading holds, the protocols most affected are those built around Curve25519, such as Tor and WireGuard. In that case the ML-KEM half of a hybrid key exchange and WireGuard's preshared key still protect confidentiality.

On 3 December 2026, Cloudflare moved its target for being fully post-quantum, post-quantum authentication included, from 2029 to 2027, and its connections to origin servers already support post-quantum encryption[^16].

On 3 December 2026, Chrome announced that from 15 March 2027 it will stop trusting certification authorities (CAs) that use ECDSA P-256 keys. Sites whose certificates chain to such a CA need a new certificate, and Chrome will show a full-page warning on those that do not get one[^17]. Chrome also encourages sites to move their own keys off P-256 and to adopt X25519MLKEM768, and plans post-quantum authentication through Merkle Tree Certificates (MTCs), expected with CAs early in 2027. The announcement gives the reason as protecting traffic "from emerging attacks" and does not say whether P-256 has been weakened.

## Deployment in major systems, 2022 to 2026

The status of each item below was checked against the projects' official documentation and announcements in October 2026. The Tor and WireGuard sections were added in December 2026.

### Browsers and TLS

- **Chrome**: Chrome 124 (April 2024) turned on the draft X25519Kyber768Draft00 hybrid by default, and Chrome 131 (November 2024) replaced it with the standardized X25519MLKEM768[^18]. The two use different TLS code points and are not wire-compatible, which is worth knowing when reading coverage from before 2025. In December 2026 Chrome also announced that it will stop trusting ECDSA P-256 CA keys from 15 March 2027 (see [the previous section](#lattice-2026))[^17]
- **Firefox**: Firefox 132 (October 2024) added X25519MLKEM768 (which Firefox calls mlkem768x25519), on by default on desktop, and on by default on Android from Firefox 145[^19]
- **Safari**: TLS 1.3 connections in iOS 26, iPadOS 26, macOS Tahoe 26, and visionOS 26 (September 2025) offer X25519MLKEM768 by default and negotiate the hybrid wherever the server supports it, and Safari and other built-in apps adopted it with that release[^20][^21]

Hybrid means performing both a classical ECDH exchange and an ML-KEM exchange and combining the results. If ML-KEM turns out to have a flaw, classical ECDH still protects the connection. This is the insurance policy the industry has broadly adopted. The November 2026 lattice research makes the insurance more concrete: as long as one of the two mathematical foundations holds, the session key cannot be recovered.

### Cloud providers

- Since October 2022, Cloudflare has supported hybrid post-quantum key agreement by default for every website and API it serves, initially with draft Kyber[^22] and now with X25519MLKEM768[^19]
- AWS added ML-KEM support to the TLS endpoints of KMS, ACM, and Secrets Manager in April 2025, with clients opting in through their SDK[^23]
- Google Cloud made ML-KEM key encapsulation and ML-DSA and SLH-DSA signatures generally available in Cloud KMS in July 2026[^24]

### Signal Protocol

Signal published PQXDH (post-quantum extended Diffie-Hellman) in 2023, adding post-quantum key encapsulation to the key agreement that sets up a conversation, initially CRYSTALS-Kyber and later ML-KEM. It was a direct answer to HNDL. PQXDH protects only the key agreement at the start of a conversation, so in October 2025 Signal added SPQR (Sparse Post-Quantum Ratchet), combining it with the existing Double Ratchet into what it calls the Triple Ratchet. Forward secrecy and post-compromise security during an ongoing conversation are now quantum-resistant too[^25]. Existing conversations move to the new protocol gradually, with nothing for users to do. The Double Ratchet itself is covered in [End-to-End Encryption Protocols](/articles/e2ee-protocols/).

### iMessage PQ3

Apple introduced the PQ3 protocol for iMessage in iOS 17.4 (March 2024), adding post-quantum algorithms to the message key exchange[^21].

### SSH and PGP

- OpenSSH 9.0 (April 2022) made the `sntrup761x25519` hybrid the default, 9.9 (September 2024) added the ML-KEM-based `mlkem768x25519-sha256`, 10.0 (April 2025) made that the default, and 10.1 (October 2025) warns when a connection negotiates a non-post-quantum algorithm[^26]
- age 1.3.0 (December 2025) added hybrid post-quantum recipients based on ML-KEM-768, and since 1.4.0 (December 2026) `age-keygen` generates post-quantum keys by default and warns when encrypting to classic keys[^27]
- The post-quantum extension to OpenPGP was published as RFC 9980 in June 2026[^28], and Sequoia PGP supports it from sequoia-openpgp 2.4.0 (July 2026)[^29]. GnuPG added Kyber encryption earlier, in 2.5.0 (July 2024), and the 2.5 series is now ready for production use, though without post-quantum signatures[^30][^31]. GnuPG follows the LibrePGP specification, which differs from the IETF one in details such as algorithm identifiers[^32]

### Tor

Tor's encryption has two layers, and only the outer one has started to migrate. The outer layer is the TLS link between a client and its guard and between relays. Since 0.4.8.17, tor supports X25519MLKEM768 on this layer when it is linked against OpenSSL 3.5.0 or later. Tor Browser is already built against OpenSSL 3.5 or later and uses the hybrid when its guard supports it[^33]. A scan by a Tor developer in June 2026 found about 45% of relays (4,326 of 9,707) supporting it. As of the forum discussion in August 2026, relays linked against LibreSSL could not use it yet because of an issue in tor itself, which Tor planned to fix in a later release.

The inner circuit keys are still negotiated with the ntor v3 handshake over X25519. Tor's design proposal 355 (March 2025, status Informational) compares several post-quantum circuit handshakes without choosing one, and notes that full post-quantum security would also require relays to have post-quantum identity keys, which is out of its scope[^34]. A v3 onion address is itself an Ed25519 public key. Proposal 355 does not cover onion services, and as of December 2026 the list of design proposals has no post-quantum proposal for them.

The TLS protection only covers links where both ends support it. Under the Tor specification, the first hop's circuit handshake (CREATE2) is sent directly on the link between the client and its guard, and each later hop's handshake is sent by the previous relay on its own link[^35]. Our reading is that if any TLS link along a circuit is still classical, someone who records that link and later gets a quantum computer can break the TLS first and then recover the circuit keys of the following hops from the handshakes on it. What relay and bridge operators can do now is link tor against OpenSSL 3.5 or later (Debian Trixie or newer). Users should keep Tor Browser updated.

### WireGuard and VPNs

WireGuard's key exchange uses X25519, and the protocol leaves room for an optional preshared key (PSK). A 32-byte secret shared in advance by both ends is mixed into the handshake, and as long as that PSK never travels over a channel protected only by classical cryptography, breaking X25519 with a quantum computer does not recover the traffic. Mullvad and Rosenpass both use a post-quantum KEM to produce that PSK, while Tailscale adds ML-KEM to the handshake itself:

- Mullvad's app originally negotiated the PSK with ML-KEM and Classic McEliece, on by default on desktop since 2025[^36]. Its 7 December 2026 guidance says it now combines ML-KEM-1024 and HQC-256, on by default on all platforms[^37]
- Rosenpass is an open-source post-quantum key exchange protocol meant to be used with WireGuard. It uses Classic McEliece and Kyber, and works with any software that takes a PSK[^38]
- Tailscale 1.106 (December 2026) adds an ML-KEM-768 hybrid step when two devices set up a tunnel. It is only used when both ends run 1.106 or later, and falls back to the original handshake if either end is older[^39]

If you run WireGuard yourself, you can set a PSK for each peer by hand, and check that every link used to generate and deliver the PSK is itself post-quantum.

### Blockchains and cryptocurrencies

- Bitcoin's ECDSA and Schnorr signatures are not secure against a large quantum computer, with the practical threat depending on when one exists
- Ethereum has proposals discussing post-quantum signature options, at a low priority for now
- The zero-knowledge proof systems in privacy coins such as Zcash and Monero face their own post-quantum migration

## Migration planning for individuals and organizations

The migration in Signal and the major browsers arrives with ordinary software updates, and what general users need to know is on the docs site in [The Scope of End-to-End Encryption](docs:basics/e2ee/). Matrix's Olm and Megolm have no post-quantum mechanism as of December 2026, and the specification discussion remains open[^40].

Needing active planning:

- **Enterprise PKI and certificates**: certificates used for signing, authentication, and long-term attestation need an ML-DSA or SLH-DSA path. The CA/Browser Forum's Server Certificate Working Group is discussing a ballot to allow ML-DSA certificates, and the draft was still being revised as of its May 2026 minutes[^41]
- **DNSSEC**: DNSSEC only signs and does not encrypt, so harvest-now-decrypt-later does not apply. The risk is forged signatures. Algorithm 13, widely used today, relies on ECDSA P-256, and it is Cloudflare's preferred choice[^42]. IANA's algorithm registry has assigned numbers 18 and 19 to ML-DSA-44 and to ML-DSA-44 in MTL mode, but both rest on drafts and carry only a MAY recommendation[^43], so they cannot replace algorithm 13 until resolvers and registries support them widely. Turning DNSSEC off only makes forgery easier. Keep your current settings and wait for your DNS provider to publish a migration path.
- **Software and app signing**: Android APK signatures can use RSA, ECDSA, or DSA[^44], and Debian's archive signing keys are RSA 4096[^45]. Signatures are not exposed to harvest-now-decrypt-later either. If a curve weakness or a quantum computer does materialize, the risk is that an attacker could forge updates. What users can do is install only from official sources and keep automatic updates on. Moving to post-quantum signatures is up to the operating systems and distributions.
- **Wi-Fi**: WPA3's SAE handshake requires support for group 19, the P-256 elliptic curve[^46]. As of December 2026 we found no post-quantum announcement from the Wi-Fi Alliance. Keep home and office networks on WPA3. Web and app connections carry their own TLS protection on top.
- **VPN and IPsec**: commercial VPN support for PQC is inconsistent and belongs in the evaluation when planning a corporate network. For WireGuard, see the WireGuard section above
- **Servers you manage yourself**: check that your SSH client actually negotiates a post-quantum key exchange. The `kex: algorithm` line in `ssh -v` output shows the result. On macOS as of December 2026, the built-in ssh puts `ecdh-sha2-nistp256` ahead of the post-quantum algorithms by default, so set the order with `KexAlgorithms` in `~/.ssh/config`. Servers need OpenSSH 8.5 or later for sntrup761x25519, and a TLS server using OpenSSL needs 3.5 or later to offer X25519MLKEM768. For website certificates, check that no CA in the chain uses an ECDSA P-256 key: `openssl s_client -showcerts` prints each certificate, and `openssl x509 -noout -text` shows its key type. Replace any such certificate before 15 March 2027
- **Long-term document encryption**: for legal documents, medical records, and research data, ask whether the document still has to be confidential in ten years. If it does, encrypt it with PQC
- **Hardware security modules (HSMs)**: HSMs in finance and healthcare depend on vendors shipping PQC algorithms, and the refresh cycle is long

Individuals and ordinary organizations have no need to deploy PQC by hand yet. Three things are worth doing now:

- Use tools that migrate to PQC through updates, such as the major browsers, Signal, and Cloudflare
- Inventory data that must stay confidential long-term, and deal with whatever carries high HNDL exposure first
- Include a PQC roadmap in evaluations when buying hardware or SaaS

## Compliance timelines in Taiwan, Hong Kong, and Singapore

Regulatory timelines in the region largely follow NIST and the EU. The status below was checked against regulators' announcements in October 2026, and the two items on government certificates and websites in Taiwan were added in December 2026.

In Taiwan, the picture differs by sector:

- **Government and industry**: the Administration for Digital Industries under the Ministry of Digital Affairs published version 1.0 of its Post-Quantum Cryptography Migration Guidelines in April 2025. The steps it sets out for industry are drawing up a quantum readiness plan, inventorying cryptographic assets, talking to technology vendors, and confirming supply chain readiness[^47]. For government agencies' own systems, the Administration for Cyber Security plans to publish a migration strategy and a practical reference handbook by the end of 2026[^48]
- **Government certificates**: the certificate authority behind the Citizen Digital Certificate uses an RSA 2048 key[^49], outside the scope of the P-256 concerns. Version 2.0.3 of the certificate policy for the government public key infrastructure, published in June 2026, adds rules for post-quantum cryptography and lists ML-DSA and ML-KEM. We found no rollout date[^50]. The Digital Credential Wallet app generates holder keys on P-256 (ES256)[^51].
- **Government website certificate chains**: checked with openssl on December 8, 2026, the certificate chains of www.gov.tw and wallet.gov.tw pass through a P-256 intermediate (Google Trust Services' WE1). Under Chrome's announcement, they need to be issued from a different intermediate before March 15, 2027, or visitors will see a full-page warning[^17]. Sites such as the Ministry of Digital Affairs and the FSC use RSA chains and are not affected.
- **Finance**: the Financial Supervisory Commission (FSC) published the Post-Quantum Cryptography Migration Reference Guidelines for the Financial Industry in June 2026, as a reference for institutions planning their migration. The guidelines run in three phases: governance, a cryptographic inventory, and the groundwork for crypto-agility in 2026 and 2027, pilots and shared testing from 2027 to 2029, and migration of high-risk and critical systems first, by 2035[^52]
- **Healthcare**: electronic medical records and imaging need long retention (the Medical Care Act requires records to be kept for at least seven years, and imaging and follow-up data are often kept longer), which puts healthcare at high HNDL risk and possibly first in line among Taiwan's sectors to need active PQC planning

The Hong Kong Monetary Authority (HKMA) published a white paper on quantum preparedness in the banking sector in July 2026, together with the first Quantum Preparedness Index. The first score is 2.3 out of 10, and the target is full sector readiness, a score of 10, by 2030[^53]. The Securities and Futures Commission (SFC) is the other relevant regulator, and retention rules for medical and other long-lived records differ from Taiwan's.

The Monetary Authority of Singapore (MAS) issued an advisory to financial institutions on the cybersecurity risks of quantum computing in February 2024. It centres on crypto-agility, is advisory in nature, and sets no migration deadline[^54].

Across jurisdictions, the transferable judgement stays the same: follow the NIST and EU timelines, and handle long-lived data with high HNDL exposure first.

## Related reading

- [The "AI breaks encryption" rumours and the post-quantum response](/articles/ai-encryption-rumours/)
- [End-to-End Encryption Protocols](/articles/e2ee-protocols/)
- [Zero-Knowledge Identity and Payments](/articles/zk-identity-payments/)
- [Decentralized Website Publishing](/articles/dweb-ipfs-onion/)
- [Threat modeling](docs:basics/threat-model/)
- [Journalists and source protection](docs:scenarios/journalist/)
- [Tor WebTunnel Bridge Setup Guide](/join/setup-tor-webtunnel/)

[^1]: [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final), NIST
[^2]: [A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography), European Commission
[^3]: [The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF), National Security Agency
[^4]: [Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), UK National Cyber Security Centre
[^5]: [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography), UK National Cyber Security Centre
[^6]: [NIST IR 8545: Status Report on the Fourth Round of the PQC Standardization Process](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf), NIST
[^7]: [NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption), NIST
[^8]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices), Anthropic
[^9]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/), Cryptography Incident Review Group
[^10]: [Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/), Cloudflare
[^11]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), NSA
[^12]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/), NSA
[^13]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography), Anthropic
[^14]: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), Filippo Valsorda
[^15]: [The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't](https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams), Bitsight
[^16]: [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/), Cloudflare
[^17]: [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), Google
[^18]: [A new path for Kyber on the web](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html), Google Security Blog
[^19]: [Post-quantum cryptography support](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/), Cloudflare
[^20]: [Prepare your network for quantum-secure encryption in TLS](https://support.apple.com/en-us/122756), Apple
[^21]: [Get ahead with quantum-secure cryptography](https://developer.apple.com/videos/play/wwdc2025/314/), Apple WWDC25
[^22]: [Post-quantum cryptography for all](https://blog.cloudflare.com/post-quantum-for-all/), Cloudflare
[^23]: [ML-KEM post-quantum TLS now supported in AWS KMS, ACM, and Secrets Manager](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/), AWS
[^24]: [Future-proofing data integrity: Quantum-safe digital signatures in Cloud KMS](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms), Google Cloud
[^25]: [Signal Protocol and Post-Quantum Ratchets](https://signal.org/blog/spqr/), Signal
[^26]: [OpenSSH Release Notes](https://www.openssh.org/releasenotes.html), OpenSSH
[^27]: [age v1.3.0](https://github.com/FiloSottile/age/releases/tag/v1.3.0), [age v1.4.0](https://github.com/FiloSottile/age/releases/tag/v1.4.0), age
[^28]: [RFC 9980: Post-Quantum Cryptography in OpenPGP](https://www.rfc-editor.org/info/rfc9980/), IETF / RFC Editor
[^29]: [sequoia-openpgp NEWS](https://gitlab.com/sequoia-pgp/sequoia/-/blob/main/openpgp/NEWS), Sequoia PGP
[^30]: [GnuPG 2.5.0 released for public testing](https://lists.gnupg.org/pipermail/gnupg-announce/2024q3/000484.html), [GnuPG 2.5.13 released](https://lists.gnupg.org/pipermail/gnupg-announce/2025q4/000498.html), GnuPG
[^31]: [Plans for Post-Quantum Cryptography in GnuPG](https://lists.gnupg.org/pipermail/gnupg-users/2026-April/068249.html), gnupg-users
[^32]: [Specification for Kyber in GnuPG](https://lists.gnupg.org/pipermail/gnupg-devel/2024-May/035558.html), gnupg-devel
[^33]: [Post-Quantum Cryptography in Tor's TLS Layer: Help needed!](https://forum.torproject.org/t/tor-relays-post-quantum-cryptography-in-tors-tls-layer-help-needed/21288), Tor Project Forum
[^34]: [Proposal 355: Options for postquantum circuit extension handshakes](https://spec.torproject.org/proposals/355-revisiting-pq.html), Tor Project
[^35]: [Creating and extending circuits](https://spec.torproject.org/tor-spec/create-created-cells.html), Tor Specifications
[^36]: [Quantum-resistant tunnels are now the default on desktop](https://mullvad.net/en/blog/quantum-resistant-tunnels-are-now-the-default-on-desktop), Mullvad
[^37]: [The new post-quantum guidance](https://mullvad.net/en/blog/the-new-post-quantum-guidance), Mullvad
[^38]: [Rosenpass](https://rosenpass.eu/), Rosenpass
[^39]: [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange), Tailscale
[^40]: [Quantum-resistant crypto (matrix-org/matrix-spec#975)](https://github.com/matrix-org/matrix-spec/issues/975), Matrix
[^41]: [2026-05-21 Minutes of the Server Certificate Working Group](https://cabforum.org/2026/05/21/2026-05-21-minutes-of-the-server-certificate-working-group/), CA/Browser Forum
[^42]: [DNSSEC](https://developers.cloudflare.com/dns/dnssec/), Cloudflare
[^43]: [Domain Name System Security (DNSSEC) Algorithm Numbers](https://www.iana.org/assignments/dns-sec-alg-numbers/dns-sec-alg-numbers.xhtml), IANA
[^44]: [APK signature scheme v2](https://source.android.com/docs/security/features/apksigning/v2), Android Open Source Project
[^45]: [Archive Signing Keys](https://ftp-master.debian.org/keys.html), Debian
[^46]: [hostapd.conf](https://git.w1.fi/cgit/hostap/plain/hostapd/hostapd.conf), hostap
[^47]: [數產署攜手後量子資安產業聯盟發布「後量子密碼遷移指引」](https://moda.gov.tw/ADI/news/latest-news/16090) (in Chinese), Administration for Digital Industries, Ministry of Digital Affairs
[^48]: [資安署規劃年底公布量子遷移政策](https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=13220) (in Chinese), Information Security Magazine
[^49]: [Certification Practice Statement v2.1](https://moica.nat.gov.tw/moica//upload/law/18e8906dc57000004f9d.pdf) (in Chinese), Ministry of the Interior Certificate Authority
[^50]: [GPKI Certificate Policy v2.0.3](https://grca.nat.gov.tw/download/gpki_CP_v2.0.3.pdf) (in Chinese), Government Root Certification Authority
[^51]: [TWDIW-official-app](https://github.com/moda-gov-tw/TWDIW-official-app), Ministry of Digital Affairs
[^52]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News) (in Chinese), Financial Supervisory Commission
[^53]: [HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era](https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/), Hong Kong Monetary Authority
[^54]: [Advisory on Addressing the Cybersecurity Risks Associated with Quantum](https://www.mas.gov.sg/regulation/circulars/advisory-on-addressing-the-cybersecurity-risks-associated-with-quantum), Monetary Authority of Singapore
