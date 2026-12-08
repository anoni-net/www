---
title: Skill self-assessment
description: A self-assessment checklist across Tor, Tails, and OONI, split into three levels — awareness, hands-on use, and contribution. Work out where you currently stand with each tool and what to do next, with no need to be at the same level in all three.
---

This form helps you work out how well you know Tor, Tails, and OONI. Tor is the foundation of anonymous browsing, Tails is an operating system for situations with higher security needs, and OONI measures internet censorship. You do not need to assess all three; pick the ones related to what you want to work on. Each level has a "Start here" list of introductory reading that gets you to the next level.

!!! info "How to use this form"

    | Level | What you can do | Who it is for |
    |-------|----------------|-------------|
    | **Awareness** | Read documentation, understand concepts | Anyone interested in internet freedom |
    | **Practice** | Install and operate tools in daily use | Journalists, civil society workers, anyone who needs to protect their communications |
    | **Contribute** | Build infrastructure, analyze data, participate in the community | Open-source community members with basic command-line or data analysis skills |

<figure markdown="span">
    <img class="diagram-tall" src="https://assets.anoni.net/diagrams/skill-level-matrix-v4.en.svg"
        alt="A three-by-three table. The columns are Tor, Tails, and OONI; the rows are the know, use, and contribute levels. At the know level, suited to anyone curious, that means explaining onion routing for Tor, saying how Tails differs from an ordinary operating system, and saying what OONI measures. At the use level, suited to journalists and civil society workers, it means installing Tor Browser and connecting with a bridge, building a bootable Tails USB, and running Probe to produce a report. At the contribute level, suited to open source contributors, it means running a relay, bridge, or WebTunnel; backing up Persistent Storage and managing GnuPG keys; and running chosen tests from the command line while curating lists and analysing raw data. The three columns are independent.">
    <figcaption>What the same level means on each of the three tools. Each cell has its own checklist on the page, and each level lists the reading to catch up on.</figcaption>
</figure>

The three sections below each expand one tool across its three levels. Read across instead, and the same “contribute” level is running relays for Tor, key and persistent-storage management for Tails, and command-line testing and data analysis for OONI. The three columns are independent, and there is no need to fill in all of them.

## Tor skills

=== "Awareness"

    **Self-assessment** (check the items you can already do):

    - [ ] I can explain how Tor works (onion routing, a three-hop circuit).
    - [ ] I can explain why internet freedom matters and what anonymous networks are for.
    - [ ] I can describe the current state of internet freedom in my region.
    - [ ] I can describe differences in internet freedom across regions and give specific examples.

    ??? tip "Not there yet? Start here."
        1. Read "[What is Tor?](docs:tools/what-is-tor/)" (about 5–10 minutes)
        2. Read "[Anonymity networks](/about/anonymity-network/)"
        3. Read "[Anonymity, privacy, pseudonymity, and confidentiality](docs:basics/anonymity-vs-privacy/)"
        4. Read "[Networked freedom in the Asia-Pacific](/about/internet-freedom/)"
        5. Come back and check the items above to confirm your understanding.

    !!! abstract "Reference"

        ??? question "How Tor works"

            Start with "[What is Tor?](docs:tools/what-is-tor/)".

            Tor stands for "The Onion Router". Your connection passes through three randomly chosen relays before it reaches its destination. Tor Browser is built by the Tor Project on top of Firefox ESR, and it can also open `.onion` websites.

            <i data-icon="octicons-question-24"></i> **More details**

            1. **Background**: Tor was originally developed by the U.S. Naval Research Laboratory to protect government communications. It was later made available to the public to support freedom of speech and privacy.
            2. **How it works**: Tor encrypts your traffic and routes it through several relays, so others find it hard to trace where it came from.
            3. **Privacy and security**: Your ISP and anyone watching the network can see that you are using Tor, but not which sites you visit. Tor can also get around geo-blocking and censorship.
            4. **Limitations**: Speeds are typically slower than regular connections. If you reveal identifying information yourself (for example by logging into an account), you can still be recognised.
            5. **Legal considerations**: Some countries restrict the use of Tor. Check local rules before you use it.

        ??? question "Why internet freedom matters, and what anonymous networks are"

            Start with "[Networked freedom in the Asia-Pacific](/about/internet-freedom/)".

            <i data-icon="octicons-question-24"></i> **More details**

            1. **Importance of internet freedom**: Internet freedom involves freedom of speech, the flow of information, and the right to privacy. Where the internet is free, people can exchange ideas and find information without worrying about being blocked or watched. In some countries, governments block websites, restrict social media, or monitor personal traffic.
            2. **What is an anonymous network**: An anonymous network lets you browse without revealing who you are. It relies on layered encryption and routing, such as Tor's onion routing, so others find it hard to trace your traffic.
            3. **Benefits and risks**: Anonymous networks protect privacy and help people get around censorship, and some people also use them for illegal activity. Before relying on one, understand what anonymity does and does not protect.

        ??? question "What is the current state of internet freedom in your region?"

            Internet freedom varies significantly by location. Here are some angles to consider:

            <i data-icon="octicons-question-24"></i> **More details**

            1. **International rankings**: Freedom House publishes an annual *Freedom on the Net* report, assessing countries on obstacles to access, limits on content, and violations of user rights. It is a good place to start.
            2. **Taiwan**: Taiwan ranks near the top for internet freedom in several international assessments. People can freely access most international websites and openly express political views. Disinformation and online harassment remain ongoing challenges.
            3. **Hong Kong and Malaysia as reference points**: After the National Security Law took effect, internet freedom in Hong Kong declined. Malaysia has also seen content blocks during politically sensitive periods. Both cases show how quickly internet freedom can change.

        ??? question "Internet freedom differences across regions"

            Conditions vary a lot between regions, so it is worth searching on your own. Here are some starting points:

            **Keywords**

            1. **Freedom on the Net**: Search for "Freedom House Internet Freedom Report" to find country rankings.
            2. **Great Firewall**: China's internet censorship mechanism.
            3. **National Security Law**: The law in Hong Kong that has affected internet freedom.
            4. **Internet Shutdowns**: Events in Myanmar, Iran, and other countries.
            5. **Internet Surveillance Laws**: Surveillance measures and their impact in various countries.

            **Notable events**

            1. **2021 Myanmar military coup**: Its impact on internet freedom in the country.
            2. **Singapore's POFMA**: The Protection from Online Falsehoods and Manipulation Act and its effects.
            3. **Thai protests and royal criticism**: Government suppression of online speech.
            4. **Vietnam's content blocking**: Specific examples of controlled internet use.

=== "Practice"

    **Self-assessment** (check the items you can already do):

    - [ ] I can download and install the Tor Browser.
    - [ ] I can explain when to use Bridge, Snowflake, or WebTunnel.
    - [ ] I can explain whether and when to pair Tor with a VPN, and the differences between the two approaches.
    - [ ] I can connect to Tor both directly and via a bridge, and have used it for at least one week.
    - [ ] I can switch the current Tor circuit (New Tor Circuit).
    - [ ] I can access `.onion` websites.

    ??? tip "Not there yet? Start here."
        1. Go to the [Tor Project website](https://www.torproject.org/download/) and download the Tor Browser.
        2. After installing, use Tor Browser for everyday browsing for at least a week to get used to it.
        3. Try opening the community's `.onion` site, and try connecting through a bridge as well.

    !!! abstract "Reference"

        ??? question "How to connect with Tor Browser"

            The [Tor Browser](https://www.torproject.org/download/) is built on [Firefox ESR](https://www.mozilla.org/en-US/firefox/enterprise/) and routes all browsing through the Tor network, including `.onion` sites. [Brave](https://brave.com/) can also reach `.onion` sites through its private window with Tor. [Mullvad Browser](https://mullvad.net/en/browser) shares Tor Browser's anti-fingerprinting work but has no Tor network layer, so it cannot reach `.onion` sites on its own.

            Tor Browser works like a regular browser, with defaults that favour privacy and block ad tracking. Traffic to regular websites passes through three random Tor relays. Traffic to `.onion` sites never leaves the Tor network: you and the site each build a three-relay circuit, and the two meet at a rendezvous point.

            <i data-icon="octicons-question-24"></i> **More details**

            1. **Anonymous browsing**: Traffic is routed through randomly selected relay servers with multiple layers of encryption, making the source very hard to trace.
            2. **Bypassing censorship**: Your ISP only sees a connection to a Tor entry relay, not the site you are visiting, so it cannot filter by destination.
            3. **Temporary-use design**: When you close Tor Browser, all browsing history, cookies, and login data are automatically cleared.
            4. **Open source**: Tor's source code is publicly available, allowing developers and security experts to audit and fix potential issues.

        ??? question "Tor bridge types: Bridge, Snowflake, WebTunnel"

            Bridges are entry points for people whose network blocks Tor. There are three common types:

            1. **Bridge**: The most basic type, usually obfs4. Bridges are not listed in the public relay directory, so censors have a hard time finding all of them. You can request bridge addresses and enter them manually. (See how to get a [Tor Bridge](https://bridges.torproject.org/))
            2. **Snowflake**: Volunteers' browsers or programs act as temporary proxies that relay your traffic to Tor over WebRTC. There are many proxies and their addresses keep changing, which makes it harder to block. (See how to install [Snowflake](https://snowflake.torproject.org/))
            3. **WebTunnel**: Uses an HTTPS server as the entry point. Its traffic is nearly indistinguishable from regular HTTPS traffic, making it effective against sophisticated blocking. (See how to set up [WebTunnel](https://community.torproject.org/relay/setup/webtunnel/))

        ??? question "When to use each bridge type"

            1. **Bridge**: Use when your network has basic Tor blocks (e.g., schools, workplaces). Sufficient for most IP-based blocks.
            2. **Snowflake**: Use where censorship relies on deep packet inspection (DPI), such as in China or Iran.
            3. **WebTunnel**: Try it when the other types fail. Its traffic looks like an ordinary HTTPS website, which makes it harder to identify.

        ??? question "Can I use Tor with a VPN?"

            You can combine a VPN with Tor in two orders:

            1. **Tor-over-VPN**: Connect to a VPN first, then connect to Tor. This is the more common approach. Your ISP only sees the VPN, not that you are using Tor, and the VPN can get around blocks on Tor entry relays. The trade-off is that the VPN provider knows you are using Tor.
            2. **VPN-over-Tor**: Connect to Tor first, then use a VPN through Tor. This is rare, needs a VPN provider that accepts connections from Tor, and does not necessarily do more to hide your IP address.

        ??? question "Install Tor Browser and use it for at least one week"

            1. Go to the [Tor Project website](https://www.torproject.org/) and download the Tor Browser for your operating system.
            2. Install and launch Tor Browser.
            3. For the next week, use Tor Browser for all your everyday browsing. Note which sites fail to load, slow down, or ask for extra verification.

        ??? question "Connect via direct connection and bridge"

            1. When you launch Tor Browser, it shows a connection screen. Click Connect to connect directly to Tor.
            2. Once connected, enter a URL to browse. A direct connection works in places that do not block Tor.
            3. Click the first icon on the left side of the address bar (Tor Circuit, similar to <i data-icon="map-marker-path"></i>) to view your current relay path.
            4. If Tor is blocked in your network, go to Settings, Connection, Bridges. Choose a built-in bridge type, or enter bridge information you obtained elsewhere.

        ??? question "Switch the current Tor circuit"

            1. Click the Tor Circuit icon in the address bar to view your current connection path.
            2. Click "New Tor circuit for this site" to build a new circuit for that site. This helps when a website blocks your current exit relay; the new exit is usually in a different country.

        ??? question "Connect to `.onion` websites"

            1. Open the [docs site](https://anoni.net/docs/en/) in Tor Browser and look for the purple "`.onion` available" button in the address bar. Clicking it takes you to the `.onion` address. The button means the site publishes its own `.onion` address.
            2. DuckDuckGo also has a `.onion` address: <https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/>

=== "Contribute"

    **Self-assessment** (check the items you can already do):

    - [ ] I can clearly distinguish between Tor (The Onion Router), the Onion network, and Tor Browser.
    - [ ] I can set up a Tor bridge using the Snowflake browser extension.
    - [ ] I can run the Tor service and route other applications through it using SOCKS v5.
    - [ ] I can look up relay status by region on [metrics.torproject.org](https://metrics.torproject.org).
    - [ ] I can set up and maintain a Tor relay.
    - [ ] I can set up a Tor Bridge or WebTunnel relay.
    - [ ] I can host a `.onion` website.

    ??? tip "Not there yet? Start here."
        1. Complete all items in the Practice level first.
        2. Read "[Tor Relay Setup Guide](/join/setup-tor-relay/)" for the full installation and configuration process.
        3. See "[Tor Relay Watch](/projects/pulse/)" to learn how to observe relay status.
        4. See "[Tor Snowflake](/join/tor-snowflake/)" to learn how to run a Snowflake bridge via browser extension or standalone program.

    !!! abstract "Reference"

        ??? question "Tor vs. Onion network vs. Tor Browser"

            - **Tor (The Onion Router)**: The underlying anonymous routing technology. Traffic passes through multiple relays with layers of encryption, making the source very hard to trace.
            - **Onion network**: The network of onion services accessible only via Tor, identified by `.onion` addresses.
            - **Tor Browser**: A Firefox ESR-based browser with Tor built in, making it easy for regular users to access Tor and `.onion` sites.

        ??? question "Set up a Tor bridge using the Snowflake browser extension"

            Snowflake lets you use your browser as a temporary Tor bridge, helping users in censored regions connect to Tor.

            1. Install the [Snowflake extension](https://snowflake.torproject.org/) in Chrome or Firefox.
            2. It runs automatically after installation. The extension icon shows the number of connections currently being relayed.
            3. See the "[Tor Snowflake](/join/tor-snowflake/)" page for detailed instructions.

        ??? question "Run the Tor service and connect via SOCKS v5"

            Beyond Tor Browser, you can install and run the Tor service directly on your system to let other applications use Tor via SOCKS v5.

            1. Install on Debian/Ubuntu: `apt install tor`
            2. The default SOCKS v5 port is `9050`.
            3. In any application that supports SOCKS v5 proxy, set the proxy server to `127.0.0.1:9050`.
            4. Verify the connection with: `curl --socks5-hostname 127.0.0.1:9050 https://check.torproject.org/api/ip`

        ??? question "Look up relay status on metrics.torproject.org"

            [Tor Metrics](https://metrics.torproject.org) provides statistics on the Tor network, including relay counts, bandwidth usage, and geographic distribution.

            1. Go to [Relay Search](https://metrics.torproject.org/rs.html) to search relays by country, nickname, or fingerprint.
            2. For Taiwan, enter `country:tw` in the search box to list the relays currently running there.
            3. "[Tor Relay Watch](/projects/pulse/)" has the community's charts of relay data.

        ??? question "Set up and maintain a Tor relay"

            Setting up a Tor relay requires basic Linux skills and a server with a static IP and stable bandwidth.

            See "[Tor Relay Setup Guide](/join/setup-tor-relay/)" for the full guide, covering:

            - Middle relay installation and configuration (`/etc/tor/torrc`)
            - Running multiple instances with `tor-instance-create`
            - Monitoring with nyx, and post-installation best practices

            For a bridge that survives heavy censorship, see "[Tor WebTunnel Bridge Setup Guide](/join/setup-tor-webtunnel/)".

        ??? question "Host a `.onion` website"

            A `.onion` website is an onion service reachable only through Tor. To set one up, configure Tor on your server and tell it which local port the onion service should forward to.

            See the official guide: [Tor Project | Set up Your Onion Service](https://community.torproject.org/onion-services/setup/).

## Tails skills

=== "Awareness"

    **Self-assessment** (check the items you can already do):

    - [ ] I can explain what Tails is and how it differs from a regular operating system.
    - [ ] I can describe the main use cases for Tails and its key limitations.
    - [ ] I can explain why internet freedom matters and what anonymous networks are. (Same as Tor Awareness)
    - [ ] I can describe the current state of internet freedom in my region. (Same as Tor Awareness)

    ??? tip "Not there yet? Start here."
        1. Read "[What is Tails?](docs:tools/what-is-tails/)" (about 5–10 minutes), then [tails.net](https://tails.net/) for the upstream documentation.
        2. The background knowledge on internet freedom and anonymous networks is the same as the Tor Awareness level. Complete the [Tor skills](#Tor-skills) section first, then come back.
        3. Come back and check the items above to confirm your understanding.

    !!! abstract "Reference"

        ??? question "What is Tails and how does it work?"

            Tails is a portable operating system built with security at its core. It boots from a USB drive, runs in RAM, and leaves no record of your session on the computer after shutdown. All outgoing network connections go through Tor.

            See [tails.net](https://tails.net/) for the full introduction.

        ??? question "Why internet freedom matters, and what anonymous networks are"

            This background knowledge is the same as the Tor Awareness level. See the [Tor skills](#Tor-skills) section and "[Networked freedom in the Asia-Pacific](/about/internet-freedom/)".

        ??? question "What is the current state of internet freedom in your region?"

            This background knowledge is the same as the Tor Awareness level. See the [Tor skills](#Tor-skills) section.

=== "Practice"

    **Self-assessment** (check the items you can already do):

    - [ ] I can create a Tails bootable USB drive and boot into Tails.
    - [ ] I know which Mac models cannot run Tails and why.
    - [ ] I understand the main use cases and limitations of Tails.
    - [ ] I can create a Persistent Storage volume.
    - [ ] I can configure a Bridge to adjust Tails's Tor connection.
    - [ ] I can share files securely with OnionShare, and have used Tails for at least one week.

    ??? tip "Not there yet? Start here."
        1. Go to [tails.net](https://tails.net/) and download the Tails image.
        2. Prepare a USB drive with at least 8 GB and use [Balena Etcher](https://etcher.balena.io/) to create the bootable drive.
        3. Follow the [official Tails installation guide](https://tails.net/install/index.en.html) to create the drive and boot from it.
        4. Use Tails for daily tasks for at least one week to get familiar with its features.

    !!! abstract "Reference"

        ??? question "How to create a Tails bootable USB drive"

            - **Download Tails**: Go to [tails.net](https://tails.net/) and download the Tails image.
            - **Prepare tools**: You need a USB drive with at least 8 GB and a tool such as [Balena Etcher](https://etcher.balena.io/) or [Rufus](https://rufus.ie/en/).
            - **Create the drive**: Follow the [official installation guide](https://tails.net/install/index.en.html) for your operating system.

        ??? question "How to boot from USB"

            - **Enter BIOS/UEFI settings**: Restart the computer and press the appropriate key (e.g., F2, F12, Delete) to enter BIOS or UEFI settings.
            - **Adjust boot order**: Set the USB drive as the primary boot device. Save and restart — the system will boot from USB automatically.

        ??? question "Which Mac models cannot run Tails?"

            - **Not supported at all**: Apple Silicon Macs (M-series chips). Tails only runs on x86-64, so this is an architecture limitation and no boot setting will change it.
            - **May need configuration**: Intel Macs with an Apple T2 chip, where Startup Security Utility blocks booting from external media until you relax the secure boot setting. See the [Tails system requirements](https://tails.net/doc/about/requirements/).

        ??? question "Tails use cases and limitations"

            - **Use cases**: Tails is designed for people who need strong privacy protection, such as journalists, human rights workers, or anyone who wants to browse anonymously. It runs in RAM and leaves no data on the computer after shutdown.
            - **Limitations**:
                1. **Hardware compatibility**: Some newer Wi-Fi cards have no working driver.
                2. **Learning curve**: Tails is based on Linux (Debian) with the GNOME desktop, which may take some getting used to if you are not familiar with Linux.
                3. **Persistent storage**: Tails keeps nothing by default. Files outside the encrypted Persistent Storage disappear when you shut down.
                4. **Frequent updates**: Tails releases often to fix security issues, so keep it up to date.

        ??? question "Create Persistent Storage"

            - After booting into Tails, open **Apps ▸ Tails ▸ Persistent Storage**.
            - Follow the instructions to set up the encrypted Persistent Storage, where you can keep configuration files, email, and other personal data.
            - Next time you start Tails, enter its passphrase on the Welcome Screen to unlock it.

        ??? question "Configure a Bridge for Tails's Tor connection"

            - After Tails starts, you will see a screen for configuring the Tor connection.
            - If your network blocks Tor, choose to connect with a bridge.
            - Select a built-in bridge type, or manually enter bridge information you have obtained elsewhere.

        ??? question "Share files with OnionShare"

            - OnionShare is a tool for securely sharing files over the Tor network, covered in full in [OnionShare](docs:tools/onionshare/). It comes pre-installed in Tails.
            - Open OnionShare from the Apps menu.
            - Drag and drop files into OnionShare, or select them manually.
            - After starting the share, OnionShare generates a `.onion` URL. Share it with trusted people so they can download the files using Tor Browser.

=== "Contribute"

    **Self-assessment** (check the items you can already do):

    - [ ] I can set up Gmail in Thunderbird for sending and receiving email (IMAP).
    - [ ] I can update Tails to the latest version.
    - [ ] I understand how MAC Address Anonymization works in Tails.
    - [ ] I can back up my Persistent Storage to another USB drive.
    - [ ] I can manage passwords with GNOME Secrets.
    - [ ] I can create an OpenPGP key pair and encrypt files using GnuPG and Kleopatra.
    - [ ] I can send an encrypted email using Thunderbird.

    ??? tip "Not there yet? Start here."
        1. Complete all items in the Practice level first.
        2. Open Thunderbird in Tails and follow the setup wizard to configure your IMAP account.
        3. Refer to the [official Tails documentation](https://tails.net/doc/index.en.html) for guides on GNOME Secrets and GnuPG.

    !!! abstract "Reference"

        ??? question "Set up Gmail in Thunderbird (IMAP)"

            1. Open Thunderbird in Tails.
            2. Follow the setup wizard and enter your Gmail address. Choose IMAP.
            3. Thunderbird signs in to Gmail with Google's OAuth2 flow, so a browser window opens for you to authorise it. Google [does not recommend App Passwords](https://support.google.com/accounts/answer/185833) and they are unnecessary for current clients, so only fall back to one if your client cannot do OAuth2.
            4. Once configured, your email will be transmitted through the Tor network.

        ??? question "Update Tails to the latest version"

            - Tails checks for updates automatically and shows a notification on the desktop when a new version is available.
            - Most releases can be installed as an automatic upgrade by following the prompts. When an automatic upgrade is not possible, a manual upgrade needs another Tails USB drive or another computer.
            - See the [official Tails upgrade guide](https://tails.net/doc/upgrade/index.en.html) for detailed steps.

        ??? question "MAC Address Anonymization"

            - A MAC address is the hardware identifier of a network card, visible to other devices on the same local network.
            - Tails enables MAC Address Anonymization by default — it uses a random MAC address each time it starts, so your device is harder to recognise on the same Wi-Fi network.
            - If your network requires a fixed MAC address to connect (e.g., corporate networks), you can turn this off temporarily on the Welcome Screen.

        ??? question "Back up Persistent Storage"

            - You can clone your Persistent Storage to another Tails USB drive as a backup.
            - Open Apps ▸ Tails ▸ Tails Cloner, follow the steps, and tick the option to clone the Persistent Storage as well.
            - Regular backups are recommended in case your USB drive is damaged or lost.

        ??? question "Manage passwords with GNOME Secrets"

            - GNOME Secrets replaces KeePassXC as the built-in password manager starting from Tails 7.6, integrating more tightly with the GNOME desktop environment.
            - Launch it, create a new password database, and set a master password.
            - Store all your account passwords in the database. You only need to remember the master password.
            - GNOME Secrets uses the same database format as KeePassXC, so existing KeePassXC password databases can be opened directly in GNOME Secrets.
            - Save the database file in Persistent Storage so it is available the next time you use Tails.

        ??? question "Create an OpenPGP key pair and encrypt files"

            1. Open Kleopatra in Tails (Apps ▸ Accessories).
            2. Create a new OpenPGP key pair (a public key and a private key).
            3. Share your public key with others so they can encrypt files or emails they send to you.
            4. Store your private key in Persistent Storage.
            5. Use Kleopatra to encrypt or decrypt files, and Thunderbird to send encrypted emails.

        ??? question "Send an encrypted email with Thunderbird"

            - Once you have an OpenPGP key pair and Thunderbird is set up, try sending an encrypted email to the community at `whisper@anoni.net`.
            - The public key for `whisper@anoni.net` is on the "[Stay informed](/contact/)" page.
            - Compose the email in Thunderbird, choose to encrypt it, and send. The recipient will decrypt it using their private key.

## OONI skills

=== "Awareness"

    **Self-assessment** (check the items you can already do):

    - [ ] I can explain what OONI is and what it is for.
    - [ ] I can distinguish between network surveillance and network censorship.
    - [ ] I can explain how OONI Probe testing works.
    - [ ] I can describe differences in network surveillance and censorship across regions.

    ??? tip "Not there yet? Start here."
        1. Read "[What is OONI?](/projects/asn-coverage/what-is-ooni/)" (about 5–10 minutes)
        2. Read "[Networked freedom in the Asia-Pacific](/about/internet-freedom/)"
        3. Come back and check the items above to confirm your understanding.

    !!! abstract "Reference"

        ??? question "What is OONI?"

            Start with "[What is OONI?](/projects/asn-coverage/what-is-ooni/)".

        ??? question "Network surveillance vs. network censorship"

            - **Network surveillance**: The monitoring and recording of users' online activities — such as emails, search history, website visits, and calls — by governments, organizations, or individuals. Surveillance often involves deep packet inspection (DPI) to extract specific traffic information.
            - **Network censorship**: Restricting or controlling access to certain information on the internet, including blocking websites, filtering content, or banning keyword searches. Censorship is typically implemented by governments but may also be enforced by companies or other institutions.

        ??? question "How OONI testing works"

            - OONI provides the free, open-source tool OONI Probe. Users can run tests on their own network to detect censorship.
            - OONI Probe connects to many websites and services to check whether the sites on [the OONI test list](/join/ooni-test-list/) load normally.
            - Test results are uploaded anonymously to OONI's servers and published on [OONI Explorer](https://explorer.ooni.org/) for researchers and the public.

        ??? question "Differences in surveillance and censorship across regions"

            - **Taiwan**: The internet environment is relatively open. The government does not carry out large-scale censorship or surveillance.
            - **China**: Enforces strict internet blocks and censorship under the "Great Firewall," restricting access to many foreign websites and services.
            - **North Korea**: Ordinary people have almost no access to the global internet.
            - **Russia and Iran**: Carry out varying degrees of network surveillance and website blocking.
            - See "[Networked freedom in the Asia-Pacific](/about/internet-freedom/)" for more context.

=== "Practice"

    **Self-assessment** (check the items you can already do):

    - [ ] I can install and use OONI Probe to generate a measurement report.
    - [ ] I can explain why using OONI Probe over a VPN is not recommended.
    - [ ] I understand the risks of using OONI Probe in regions with strict censorship.
    - [ ] I can explain how Autonomous System Numbers (ASNs) work.
    - [ ] I can use OONI Explorer to review recent measurement data for a specific country.
    - [ ] I can use OONI Explorer to compare measurement data across countries.
    - [ ] I can create an OONI Run link and find the corresponding online report.

    ??? tip "Not there yet? Start here."
        1. Go to [ooni.org/install/](https://ooni.org/install/) and install OONI Probe.
        2. Run a full website test and view the results.
        3. Go to [OONI Explorer](https://explorer.ooni.org/) to see where your test results appear.

    !!! abstract "Reference"

        ??? question "Install and use OONI Probe"

            - **Install**: Download OONI Probe from [ooni.org/install/](https://ooni.org/install/).
            - **Use**:
                - Choose a test type: website blocking, instant messaging app connectivity, or middlebox interference.
                - Start the test. OONI Probe runs automatically and generates results.
                - Results are uploaded to OONI's servers. You can also view detailed reports on OONI Explorer.

        ??? question "Why not use OONI Probe over a VPN?"

            - A VPN changes your traffic path and IP address, which may cause OONI Probe to measure the VPN's network environment rather than your actual local network.
            - To measure censorship on your local network, turn the VPN off while testing.

        ??? question "Risks of using OONI Probe"

            - In regions with strict censorship, running OONI Probe may attract the attention of network administrators. Understand your local network policies and assess the risks before running tests.
            - OONI Probe accesses various websites and services during testing, which may trigger network monitoring logs.

        ??? question "How ASNs work"

            - An ASN (Autonomous System Number) is the unique identifier for an Autonomous System (AS).
            - An AS is a group of IP address blocks run by a single ISP or organisation. ASes exchange routing information over BGP, and the ASN is how each one is identified there.
            - See "[ASN Diversity and Gaps in Taiwan's OONI Coverage](/projects/asn-coverage/asn-diversity/)" for an introduction.

        ??? question "Review recent measurement data on OONI Explorer"

            - Go to [OONI Explorer](https://explorer.ooni.org/).
            - Select a country in the country field.
            - Use the date range picker to select the time period you want to view.
            - Browse results by test type: website blocking, instant messaging connectivity, and more.
            - Download or record relevant data and events for further analysis.

        ??? question "Compare measurement data across countries on OONI Explorer"

            - In OONI Explorer, set the Rows axis to "Country" and use the Filters to select the countries you want to compare. ([Reference configuration](https://explorer.ooni.org/chart/mat?test_name=web_connectivity&axis_x=measurement_start_day&since=2025-05-01&until=2025-05-30&time_grain=day&axis_y=probe_cc))
            - Review differences in test results across countries, including website blocking and middlebox detection.
            - Export data as CSV for further analysis.

        ??? question "Review current internet blocking reports"

            - The OONI Explorer homepage features the latest reports and trends on global censorship and blocking.
            - Browse the [Search](https://explorer.ooni.org/search) page or search for specific services and websites to check their connectivity.
            - Also explore the [Social Media](https://explorer.ooni.org/social-media) section for test results by category.

        ??? question "Create an OONI Run link and find the report"

            - Go to [OONI Run](https://run.ooni.org/) and enter your email to get a login link.
            - Log in and fill in the required fields.
            - Add URLs to test under "Add URL+" and click "Create Link".
            - Share the link or click it to open OONI Probe and start testing. ([Example test](https://run.ooni.org/v2/10182))
            - The number in the URL (e.g., `10182` in `https://run.ooni.org/v2/10182`) is the OONI Run Link ID. Enter it in OONI Explorer to find the results. ([Example results](https://explorer.ooni.org/search?since=2025-04-29&until=2026-07-01&failure=false&ooni_run_link_id=10182))

=== "Contribute"

    **Self-assessment** (check the items you can already do):

    - [ ] I can run OONI Probe from the command line and execute specific tests.
    - [ ] I understand how test lists are curated and categorized.
    - [ ] I can review URLs in an existing test list, and flag items that need to be updated or removed.
    - [ ] I can submit a Pull Request to update a Citizen Lab test list.
    - [ ] I can process and analyze raw OONI measurement data.

    ??? tip "Not there yet? Start here."
        1. Complete all items in the Practice level first.
        2. Read "[Maintaining the OONI Test List](/join/ooni-test-list/)" to understand how lists are curated and maintained.
        3. Read "[ASN Diversity and Gaps in Taiwan's OONI Coverage](/projects/asn-coverage/asn-diversity/)" to learn how raw data is analyzed.
        4. Browse the [citizenlab/test-lists](https://github.com/citizenlab/test-lists) repository on GitHub to explore the list format for different countries.

    !!! abstract "Reference"

        ??? question "Run OONI Probe from the command line"

            OONI Probe is available as a CLI tool in addition to the GUI app:

            1. Go to the [OONI Probe CLI page](https://ooni.org/install/cli) and download the version for your system.
            2. After installing, use `ooniprobe run` to run all tests, or `ooniprobe run websites` to test websites only.
            3. The CLI suits servers and scheduled runs, for ongoing monitoring of network conditions in a particular region.

        ??? question "Test lists, and how to help maintain them"

            OONI Probe measures against the [test-lists](https://github.com/citizenlab/test-lists) project maintained by [Citizen Lab](https://citizenlab.ca/): a global list plus one per country, sorted into four categories.

            [Maintaining the OONI Test List](/join/ooni-test-list/) covers how the lists work, what shape a country list is typically in, and the review-and-pull-request workflow for helping maintain one. It needs no programming.

        ??? question "Process and analyze raw OONI measurement data"

            OONI publishes raw measurement data on AWS S3 (`ooni-data-eu-fra`, eu-central-1), which you can use to analyse ASN coverage, track a site's blocking status over time, or compare across regions.

            [ASN Observation Data Retrieval and Analysis](/projects/asn-coverage/howto/) has the retrieval scripts and commands, and [ASN Diversity and Gaps in Taiwan's OONI Coverage](/projects/asn-coverage/asn-diversity/) explains what the resulting numbers mean.

## After the assessment

This form is for your own reference. Nobody collects the results, so just pick your next step from where you landed:

- **Awareness level:** subscribe to the [newsletter](/contact/) to follow what the community is doing, or work through [Guides](docs:guides/) to fill in the gaps.
- **Hands-on level:** follow the "Not there yet? Start here." steps under each tool and actually install and use it. Bring problems to Matrix.
- **Contribution level:** pick one of the routes under "Four ways in, by what you have" on [Take part](/join/), then say in the matching Matrix room what your level is and what you would like to work on. Someone will help you get started.

You do not need to be at the same level in all three tools. Being at contribution level for OONI and awareness level for Tails is a perfectly normal place to be.
