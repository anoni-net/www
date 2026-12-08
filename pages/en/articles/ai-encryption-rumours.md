---
title: The "AI breaks encryption" rumours and the post-quantum response
description: As of 8 December 2026, neither the NSA nor the AI companies have named the affected algorithms. What each party has said, hybrid key exchange, the BN254 warning, quantum risk to cryptocurrency, and what users can do.
date: 2026-12-08
---

In early December, claims that "AI has broken encryption" spread along with two news stories, Anthropic's lattice cryptography papers and the NSA's call to speed up the move to post-quantum cryptography, and in the same week agencies and tech companies around the world sped up their move to encryption that resists quantum computers. As of 8 December, neither the NSA nor the AI companies have named the affected algorithms, nothing public shows a practical break of any encryption in use, and most people do not need to stop using any encryption tool.

## Where things stand

- **Affected algorithms**: neither the NSA nor the AI companies have said which algorithms are affected, and nothing public shows a practical break of any encryption in use
- **The papers and the NSA's discoveries are separate matters**: the attack in Anthropic's published lattice papers (lattices are the mathematics behind post-quantum encryption) would need a quantum computer far beyond anything that exists, and falls far short of breaking the standardized post-quantum algorithms. When the NSA called for a faster migration, it cited discoveries that AI companies had disclosed to the US government and that affect some cryptography in use. According to a joint statement from Anthropic and OpenAI, these are weaknesses their researchers found separately while testing unreleased models, unrelated to the papers
- **Post-quantum standards**: NIST says it remains confident in the post-quantum standards it has published, and the two AI companies' statement says those standards are not affected
- **Reported research pause**: Reuters reports that Google, OpenAI and Anthropic have paused AI-powered cryptography research at the NSA's request, with no response yet from those involved
- **Migration timelines**: the NSA and Cloudflare are speeding up the move to post-quantum cryptography. Chrome and Edge plan to stop trusting certificate authorities with P-256 keys by 15 March 2027, and sites that have not replaced their certificates will show a warning. In Taiwan, the Financial Supervisory Commission's guidelines for the financial sector and the Administration for Cyber Security's plans for government agencies (the latter according to media reports) both target 2035 for moving to post-quantum cryptography
- **Ordinary users**: keeping Signal and your browser updated is enough, with no need to switch tools
- **Tor and VPNs**: the Tor Project has not published an official statement, and a core developer says the timeline for replacing Tor's key algorithms has been accelerated. WireGuard's author recommends that users add a preshared key (an extra key set up in advance on both ends and mixed into the key exchange) and has begun planning WireGuard v2; see [Tor, Tails and VPNs](#tor-vpn)
- **Cryptocurrency**: the Ethereum Foundation separately issued a security warning about the BN254 curve, which is unrelated to the AI news. The Foundation advises users of the anonymous payment tool Tornado Cash to withdraw the funds they hold there to their own wallets over the coming weeks; see [Cryptocurrency and anonymous payments](#crypto)

## What each party has said

On 30 November, Anthropic published four mathematical papers on lattice cryptography, with results found by an internal research AI model[^1]. Lattices are the mathematical basis of post-quantum encryption. The attack in the papers would need a quantum computer far beyond anything that exists, and cryptographers who reviewed the results in advance found in an initial assessment that it falls far short of breaking the standardized algorithms, while expecting the attack to be improved[^2].

On 2 December, the US National Security Agency (NSA) told the operators of US national security systems to accelerate their move to post-quantum cryptography immediately, citing discoveries, disclosed to the US government by AI companies, that affect some cryptography in use[^3]. A joint statement from the NSA and other agencies says at the same time that the advances do not amount to an immediate and widespread threat[^4].

A 5 December joint statement from Anthropic and OpenAI says the discoveries the NSA referred to are separate weaknesses their researchers found while testing unreleased models, unrelated to the lattice papers and not affecting the post-quantum standards[^5]. The chief technology officer of the UK National Cyber Security Centre (NCSC) has also confirmed that the discovery is new and valid[^6].

Neither the NSA nor the two companies have named the affected algorithms. The first step in the NSA advisory is for agencies to take inventory of the algorithms they use, flagging any outside the NSA's approved lists, CNSA 2.0 and CNSA 1.0, with examples including EdDSA and elliptic curves other than P-384 or P-521[^7].

Based on that checklist, the cryptographer Filippo Valsorda suspects that elliptic curves widely used by browsers and SSH are likely broken or significantly weaker[^8], while the security firm Bitsight sees that list as only a checklist for taking stock[^9]. The NSA has confirmed neither reading. Let's Encrypt, Tor and WireGuard have since all said they will move towards longer curves or post-quantum algorithms[^10][^11][^12].

Next, the US National Institute of Standards and Technology (NIST) said it remains confident in its post-quantum standards and will soon publish a revised, more aggressive timeline for retiring older algorithms[^13]. Citing people familiar with the matter, Reuters reported on 6 December that Google, OpenAI and Anthropic have paused AI-powered cryptography research at the NSA's request. Neither the NSA nor the three companies immediately responded to requests for comment[^14].

Industry timelines have moved forward too. Cloudflare moved its target for going fully post-quantum from 2029 up to 2027[^15]. Chrome and Edge both plan to stop trusting certificate authorities that use P-256 keys by 15 March 2027, after which sites that have not replaced their certificates will show a full-page warning[^16][^17].

Mozilla's 3 December post says it has not been told what was discovered, but assumes at least one widely deployed public-key cryptosystem could now be within reach of state actors, an "immediate but narrow threat" to high-value targets[^18].

In Taiwan, the Administration for Cyber Security under the Ministry of Digital Affairs plans to publish a post-quantum migration policy for government agencies by the end of this year, along with a practical reference handbook[^19]. According to media reports on 4 December, the target is to complete the migration across government agencies by 2035[^20]. Guidelines the Financial Supervisory Commission issued in June recommend that the financial sector complete its migration by 2035, with the timeline to be reviewed as international standards evolve[^21]. Both plans are aimed at agencies and financial institutions, and ordinary users do not need to do anything because of them.

## What this means for ordinary users

The risk ordinary users should keep in mind is "harvest now, decrypt later": someone records encrypted connections today and stores them until they are able to decrypt them, so messages that look safe now could be read in a few years.

How much this matters depends on how long the content has to stay secret. Everyday browsing and chat mostly stop mattering after a few years. Medical records, legal documents, the identity of a source, or communication from a high-risk place can still hurt people if decrypted ten years from now, and that kind of content should get post-quantum protection first.

There is no reason to delete accounts or stop using encryption tools. Signal already uses post-quantum protection, and major browsers do too when they connect to a supporting site, so for most people keeping software updated is enough.

## Hybrid key exchange { #hybrid }

Most of the responses this time add an algorithm that resists quantum computers alongside the existing one, an approach called hybrid. In X25519MLKEM768, the key exchange browsers use, a connection derives one key with the classical X25519 and another with the post-quantum ML-KEM, then combines them into the key that actually encrypts the traffic.

An attacker has to break both to decrypt a recorded connection. If the weakness the NSA referred to lies in elliptic curves such as X25519, the ML-KEM half still holds.

The classical algorithm stays because post-quantum algorithms have had far less scrutiny from cryptographers: in 2022, SIKE, a candidate in NIST's selection process, was broken on an ordinary computer[^22]. With a hybrid, even if the post-quantum half fails, security is no worse than with the classical algorithm alone. Signal, connections between Tor relays, age 1.4.0 and Tailscale 1.106 all use a hybrid design[^23][^24][^25].

For now, hybrids are used mainly for key exchange, protecting the content of connections and files. The signatures on website certificates, which prove a site's identity, still use classical algorithms. Chrome and Edge will first drop certificate authorities with P-256 keys, and post-quantum certificates are expected from early 2027[^16].

## Tor, Tails and VPNs { #tor-vpn }

The Tor circuit key handshake and WireGuard key exchange both use X25519, one of the 256-bit elliptic curves Valsorda suspects may be weakened. The NSA has not confirmed this. As of 8 December, neither the Tor Project nor Tails has published an official statement. Tor and Tails users have no settings to change themselves; once the Tor Project ships a post-quantum version, updating the software is enough.

On 4 December, Tor core developer Nick Mathewson replied on the relay operators' mailing list that the timeline "has indeed been accelerated" and that the X448 curve "does indeed seem a likely candidate"[^11]. Today only the outer TLS layer of Tor has moved to hybrid X25519MLKEM768, while the circuit key handshake and onion service addresses have no post-quantum version yet (see [Post-Quantum Cryptography](/articles/post-quantum/) for where each layer stands).

Relay and bridge operators can upgrade the OpenSSL that tor links against to 3.5 or later, which brings post-quantum to the outer layer. Users only need to keep Tor Browser and Tails updated.

On 2 December, WireGuard author Jason Donenfeld wrote on the mailing list that anyone worried about these advances can use WireGuard's existing preshared key (an extra key set up in advance on both ends and mixed into the key exchange), or run a post-quantum key exchange inside the tunnel and put the result in the preshared key slot. He also said he has begun planning a WireGuard v2[^12].

Mullvad runs a post-quantum key exchange inside the tunnel, and its 7 December guidance says the app enables quantum-resistant tunnels by default[^26]. Mullvad's guidance gives as its reason that elliptic curve cryptography has been broken on conventional computers, citing Valsorda and others; no other primary source says this.

OpenVPN's plan, published on 4 December, negotiates hybrid X25519MLKEM768 when both ends run OpenSSL 3.5 or later[^27].

If you use a VPN, check that its post-quantum option is turned on in the app's settings (Mullvad calls it Quantum-resistant tunnel). If you import WireGuard configuration files yourself, you need to set a preshared key separately. Where a provider offers no post-quantum option, the VPN connection is protected only by classical elliptic curves, so use Signal, which already has post-quantum protection, for anything that needs to stay confidential for years. The community's VPN service Vessel already sets up a preshared key for every device (see [Checking the community's own services](#services)).

## Cryptocurrency and anonymous payments { #crypto }

If you have used an Ethereum privacy tool such as Tornado Cash, there is something to deal with now, and it has nothing to do with quantum computers. On 6 December the Ethereum Foundation published a security warning that BN254, a curve widely used for zero-knowledge proofs, should be treated as insecure, including against attackers without quantum computers[^28]. The Ethereum anonymous payment tools Tornado Cash, RAILGUN and Privacy Pools all depend on BN254. ETH and tokens in ordinary wallets are not affected by this warning.

The Foundation recommends that Tornado Cash users, over the coming weeks, withdraw their deposits one at a time to a wallet they control, watching out for fake sites and fake recovery services along the way. RAILGUN and Privacy Pools users should look to those projects for guidance. The warning does not explain why BN254 is insecure and does not mention the NSA or the AI companies' findings.

The quantum risk lies further ahead, but blockchain transactions are public forever and anyone can store them, so they have in effect already been harvested. Bitcoin, Ethereum and Monero signatures all rely on elliptic curves (different from BN254). If those curves are broken by a quantum computer, any public key that has appeared on chain could yield its private key, and the funds could be moved. Privacy coins carry an extra risk: the anonymity of past transactions could be undone after the fact.

Most projects began planning their transition before these events, and none has gone live yet. Bitcoin's draft BIP-360 proposes a new address type that keeps public keys from sitting exposed on chain for long, leaving post-quantum signatures to a later proposal[^29]. Zcash's finalized ZIP 2005 plans a new shielded pool (where Zcash holds its private funds) from which holders can still recover funds after the curves are broken and the old protocols are disabled[^30]. Funds in the older shielded pools only get this protection once they are moved into the new pool.

A Monero Research Lab discussion notes that the new address format about to be adopted still cannot stop a quantum attacker, who, once they learn a single wallet address, could recover most of that wallet's incoming payments and amounts[^31]. Organizations that publish a donation address should keep this in mind, since post-quantum encryption that can stop it has to wait for a later address format. The differences and legal risks of privacy coins, mixers and other ways to pay anonymously are covered in [The cryptocurrency privacy spectrum](docs:tools/crypto-privacy-spectrum/) on the docs site and in the [Anonymous Payments Track](/join/payments-research/).

## What you can do

- **Keep things updated**: Signal and the major browsers already use a hybrid post-quantum key exchange (one that derives the encryption key with both a classical and a post-quantum algorithm). The protection arrives with ordinary updates, and a browser uses it only when the website supports it too. How far Signal and browsers protect you is covered in [The Scope of End-to-End Encryption](docs:basics/e2ee/) on the docs site
- **No need to switch tools**: if you already use Signal, stay with it, because moving to a tool without post-quantum support would leave you with less protection. Matrix encryption has no post-quantum mechanism as of December, so we suggest Signal for anything that needs to stay confidential for years
- **Hardware keys and passkeys**: keep using them, as they still resist phishing far better than passwords. YubiKey firmware cannot be updated once programmed[^32], so your key will not become post-quantum through an update. There is also no post-quantum hardware key ready for production use yet (Yubico's is still in testing and is described as not for production use[^33]), so there is no need to replace your current key early. For which algorithms each hardware key feature uses and the interim options, see Viktor Petersson's overview[^34]
- **Files you keep for a long time**: files that must stay confidential in ten years can be encrypted with a post-quantum key. The [age file encryption tool](docs:utils/age/) on the docs site generates post-quantum keys by default and encrypts in your browser. The age command-line tool does the same from version 1.4.0, released on 1 December
- **If you run your own servers**: check that SSH and TLS actually negotiate a post-quantum key exchange. If your site's certificate is issued by a certificate authority with a P-256 key, replace it before 15 March 2027. Which algorithms to replace, and with what, is in the [replacement table](#replace) below

## Algorithm replacement table { #replace }

This table is for anyone who runs a website, server or VPN, and can be passed straight to whoever handles IT. The NSA has not named the affected algorithms, so each row gives its basis, whether a browser policy with a deadline, an upgrade you can make now, or an interim step until post-quantum versions are widespread.

| Where it is used | Common algorithm today | Replace with | Deadline and basis |
|---|---|---|---|
| Certificate authorities in your site's chain (intermediate and root) | ECDSA P-256 | Get a new certificate from your CA or hosting provider, issued by a CA that does not use P-256. Chrome recommends a CNSA 1.0 compliant CA | Before 15 March 2027, after which Chrome and Edge show a full-page warning[^16][^17] |
| Your site's own certificate key | ECDSA P-256 | ECDSA P-384 or RSA 3072. Post-quantum Merkle Tree Certificates (MTCs) are expected from early 2027 | Recommended by Chrome and Edge, no deadline[^16][^17]. Let's Encrypt also recommends requesting P-384 or RSA 3072 by default[^10] |
| Key exchange for website connections (TLS) | X25519, P-256 | Hybrid X25519MLKEM768 | Available now, offered by default from OpenSSL 3.5[^35] |
| Key exchange for SSH connections | curve25519-sha256, ecdh-sha2-nistp256 | Hybrid mlkem768x25519-sha256 | Default from OpenSSH 10.0, both ends must support it[^36] |
| SSH host and login keys | ssh-ed25519, ecdsa-sha2-nistp256 | Hybrid signature ssh-mldsa44-ed25519. If the key must stay on a hardware key, use P-384 in YubiKey PIV for now, or RSA 3072 or 4096 from firmware 5.7.4[^37] | Available from OpenSSH 10.5, both ends must upgrade[^36]. The NSA inventory list names EdDSA and curves other than P-384 and P-521 as items to flag[^7] |
| Internal PKI (VPN, intranet, devices) | ECDSA P-256, RSA 2048 | Post-quantum signatures with ML-DSA, or RSA 3072 or P-384 for roots where that is not yet possible | The NSA advisory recommends RSA 3072 or P-384 for roots[^7] |
| VPN | Elliptic-curve key exchange in WireGuard and IPsec | WireGuard with a preshared key generated by a post-quantum algorithm, IPsec with ML-KEM added | Protects against harvest now, decrypt later; see [Tor, Tails and VPNs](#tor-vpn) for each provider's approach |
| File and email encryption | age X25519 keys, PGP RSA or Curve25519 keys | age 1.4.0 post-quantum keys. Post-quantum support in PGP still varies between programs | Replace first where data must stay secret for years[^24] |
| Software and firmware signing | RSA, ECDSA, EdDSA | Post-quantum signatures with ML-DSA or SLH-DSA | NIST timeline: all quantum-vulnerable public-key algorithms deprecated after 2030 and disallowed after 2035[^38] |
| Symmetric encryption and hashing | AES, SHA-256, SHA-1 | No change needed for AES and SHA-256 or above; replace SHA-1 with SHA-256 or above | NIST assesses AES-128 and SHA-256 and above as meeting post-quantum security categories; SHA-1 is disallowed after 2030[^38] |

The 2035 date in the table is the NIST timeline finalised in October. NIST's December statement says a revised, more aggressive timeline is coming soon[^13], so the deadlines may move earlier.

To check a site's certificate chain, pull each certificate with `openssl s_client -showcerts` and inspect it with `openssl x509 -noout -text`. If `ASN1 OID` shows `prime256v1` for any of the CA certificates, that CA uses P-256. If your site sits behind Cloudflare or another hosting service, the provider chooses the CA, so ask them about their reissuance plans.

Key exchange is mostly a matter of upgrading software, and the system's OpenSSL is what matters. ML-KEM is built into OpenSSL only from 3.5, which is also a long-term support release[^35]. Programs that use the system OpenSSL, such as nginx, Apache, Postfix, curl and Python's ssl module, can use X25519MLKEM768 for key exchange only once the system's OpenSSL reaches 3.5. Here is what common distributions ship, checked against their package archives on 8 December 2026[^39][^40][^41]:

| Distribution | Bundled OpenSSL | Built-in ML-KEM |
|---|---|---|
| Ubuntu 22.04 LTS | 3.0.2 | No |
| Ubuntu 24.04 LTS | 3.0.13 | No |
| Ubuntu 25.04 | 3.4.1 | No |
| Ubuntu 25.10 | 3.5.3 | Yes |
| Ubuntu 26.04 LTS | 3.5.5 | Yes |
| Debian 12 (bookworm) | 3.0.20 | No |
| Debian 13 (trixie) | 3.5.9 | Yes |
| Alpine 3.20, 3.21 | 3.3.7 | No |
| Alpine 3.22 and later | 3.5.10 | Yes |

Once on 3.5, nginx offers X25519MLKEM768 without configuration changes, but a key exchange list hard-coded in your configuration still blocks post-quantum. A line such as `ssl_ecdh_curve X25519:prime256v1:secp384r1` has no X25519MLKEM768 in it, so nothing post-quantum is negotiated. When you upgrade, add it to the list or remove the line and use OpenSSL's defaults[^42].

The OpenSSL in a container image depends on the image's base distribution: an image based on Debian 13 or Alpine 3.22 or later bundles 3.5 even on an Ubuntu 24.04 host. Browsers and programs written in Go do not use the system OpenSSL, so the table above does not apply to them.

For SSH, look at `kex: algorithm` in the output of `ssh -v`. Other checks are in [Post-Quantum Cryptography](/articles/post-quantum/).

## Checking the community's own services { #services }

We have taken stock of our own services too. Cloudflare receives connections to our sites on our behalf, and the leg from your browser to Cloudflare already supports post-quantum key exchange. The leg from Cloudflare back to our servers supports it as well.

Management connections between our servers now use post-quantum key exchange. This week Vessel device inspection reports and research data also moved to post-quantum age keys.

On our own servers, two things are still to do. The web servers are done, and TLS on our other servers will move to post-quantum key exchange as their operating systems are upgraded. The certificates on our sites are currently issued by a certificate authority with a P-256 key, and we will replace them before 15 March 2027.

Some of our collaboration and messaging tools depend on their own development teams. CryptPad uses X25519 and Ed25519 for sharing documents and verifying who edited them, and the post-quantum version waits on CryptPad. Matrix encryption has no post-quantum mechanism yet, so for anything that needs to stay confidential for years, we suggest Signal instead. The PGP signatures on our newsletter (which let recipients confirm a message came from the community) use an Ed25519 key, and GnuPG does not support post-quantum signatures yet, so we are leaving it as it is for now.

Vessel sets up an additional preshared key for every device, protecting against someone recording a connection now and decrypting it later.

## Related reading

- [Post-Quantum Cryptography](/articles/post-quantum/)
- [An AI-found attack on lattice cryptography and the NSA's call to speed up the post-quantum transition](news:2026/12/nsa-pqc-lattice/)
- [The Scope of End-to-End Encryption](docs:basics/e2ee/)
- [The cryptocurrency privacy spectrum](docs:tools/crypto-privacy-spectrum/)

[^1]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices), Anthropic
[^2]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/), Cryptography Incident Review Group
[^3]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/), NSA
[^4]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/), NSA
[^5]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography), Anthropic
[^6]: [UK cyber agency confirms new encryption threat, separate from Anthropic research](https://therecord.media/uk-cryptography-cyber-encryption), The Record
[^7]: [Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf), National Security Agency (as republished by the American Hospital Association)
[^8]: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/), Filippo Valsorda
[^9]: [The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't](https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams), Bitsight
[^10]: [Cryptographic Algorithm Plans and Recommendations](https://letsencrypt.org/2026/12/03/crypto-algorithms), Let's Encrypt
[^11]: [On the emergency deprecation of 256-bit elliptic curve cryptography](https://lists.torproject.org/mailman3/hyperkitty/list/tor-relays@lists.torproject.org/thread/SXHMBMGZ5EYKBY5WAEUMDM4MDP2DU27H/), tor-relays mailing list
[^12]: [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html), Jason A. Donenfeld
[^13]: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), NIST
[^14]: [NSA is weighing restrictions on AI-powered cryptography work: Reuters](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html), CNBC (Reuters)
[^15]: [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/), Cloudflare
[^16]: [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/), Google
[^17]: [Post-quantum certificate changes coming to Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/), Microsoft Edge Blog
[^18]: [Accelerating our post-quantum transition](https://blog.mozilla.org/en/mozilla/post-quantum-transition/), Mozilla
[^19]: [資通安全網路月報（115年7月）](https://moda.gov.tw/ACS/press/report/20430), Administration for Cyber Security, Ministry of Digital Affairs
[^20]: [資安署：拚年底發布政府後量子密碼遷移策略　助盤點評估](https://www.cna.com.tw/news/afe/202612040272.aspx), Central News Agency
[^21]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News), Financial Supervisory Commission
[^22]: [An efficient key recovery attack on SIDH](https://eprint.iacr.org/2022/975), Wouter Castryck and Thomas Decru
[^23]: [Signal Protocol and Post-Quantum Ratchets](https://signal.org/blog/spqr/), Signal
[^24]: [age v1.4.0](https://github.com/FiloSottile/age/releases/tag/v1.4.0), age
[^25]: [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange), Tailscale
[^26]: [The new post-quantum guidance](https://mullvad.net/en/blog/the-new-post-quantum-guidance), Mullvad VPN
[^27]: [Migrating to Post-Quantum Cryptography: OpenVPN's Plan](https://blog.openvpn.net/ai-threat-to-encryption-post-quantum), OpenVPN
[^28]: [A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning), Ethereum Foundation
[^29]: [BIP-360: Pay-to-Merkle-Root (P2MR)](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki), Bitcoin BIPs
[^30]: [ZIP 2005: Ironwood Quantum Recoverability](https://zips.z.cash/zip-2005), Zcash
[^31]: [Post-quantum encryption (monero-project/research-lab#151)](https://github.com/monero-project/research-lab/issues/151), Monero Research Lab
[^32]: [YubiKey 5 Series Firmware Overview](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-firmware-overview.html), Yubico
[^33]: [PQC Beta Program](https://www.yubico.com/pqc-beta-program/), Yubico
[^34]: [Are Your Hardware Keys Still Safe? Steelmanning the NSA Panic](https://vpetersson.com/2026/12/05/are-your-hardware-keys-still-safe/), Viktor Petersson
[^35]: [OpenSSL 3.5 Series Release Notes](https://openssl-library.org/news/openssl-3.5-notes/), OpenSSL
[^36]: [OpenSSH Release Notes](https://www.openssh.org/releasenotes.html), OpenSSH
[^37]: [PIV](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-apps-piv.html), Yubico
[^38]: [IR 8547, Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final), NIST
[^39]: [openssl package in Ubuntu](https://launchpad.net/ubuntu/+source/openssl), Launchpad
[^40]: [openssl](https://sources.debian.org/src/openssl/), Debian Sources
[^41]: [openssl](https://pkgs.alpinelinux.org/packages?name=openssl), Alpine Linux packages
[^42]: [Post-Quantum Cryptography (PQC) support in NGINX](https://blog.nginx.org/blog/pqc-nginx), NGINX
