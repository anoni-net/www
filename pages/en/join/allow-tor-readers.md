---
title: Opening your website to Tor readers
description: For the person responsible for a website. How to check whether it turns away Tor readers, a message to send your contractor, and settings for Cloudflare, AWS, Google Cloud and nginx that open up reading while keeping logins, the admin area and comments protected.
---

Some readers use Tor Browser to read the news because they would rather others did not know what they are reading, or because they live somewhere that blocks Taiwanese websites.

Those readers may be unable to reach your site. In December 2026 we tested 81 websites of Taiwanese media, civil society groups, government bodies and political parties. Sixteen of them opened normally but failed over Tor, or took several attempts.

Firewalls and CDNs (services that distribute a site's content around the world) often come with ready-made rules. Once applied, they block Tor along with other anonymous connections, and the person responsible for the site may not know. Adjusting the rules opens up reading while the protection on logins and the admin area stays as it is.

!!! tip "If you are not comfortable with technical settings, do these two"

    1. Open your own site in Tor Browser and check that the front page and an article load; the next section shows how
    2. If they don't, send the message under "A message for your contractor or host" to whoever maintains the site

??? note "How we tested, and the limits"

    The sites tested are Taiwanese websites with a record of being blocked in China or Hong Kong, so they do not represent all Taiwanese websites. Each site was tried 8 times over Tor, 5 times with a plain request and 3 times with a browser, and twice directly from a server in a data centre for comparison.

    Of the 81 sites, 38 failed or were unreliable over Tor. Sixteen of those worked when connected to directly. The other 22 also failed directly, so we cannot tell whether Tor was the reason.

## Checking your site

Download Tor Browser from the [Tor Project website](https://www.torproject.org/download/). Once it has connected to Tor, open your front page and then an article.

Connections over Tor leave from an exit node, the last stop before your site. Each attempt may use a different one, and some may be blocked while others are not. The circuit icon beside the address bar lets you switch to a new circuit. Try at least three.

If you see one of the following, a protection service in front of your site has probably blocked the connection:

| Text on the page | Likely source |
|---|---|
| `Just a moment...` or `Attention Required!` | Cloudflare |
| `403 ERROR`, `The request could not be satisfied`, `Request blocked` | CloudFront, from AWS |
| `Error: Forbidden`, `Your client does not have permission to get URL` | Appears to be Google Cloud, though its documentation does not show this page |
| `One moment, please...` | A verification page from your host or another protection service |

Some pages ask readers to prove they are human. These checks usually need JavaScript, which Tor Browser turns off at its highest security level, so readers using that level cannot get through.

If the site does not open in an ordinary browser either, the problem is probably with the site itself and not related to Tor.

## A message for your contractor or host

If someone else maintains the site, you can forward the text below. Replace the square brackets with your own details.

```text
Hello,

Our website [address] does not open in Tor Browser. The page shows
[text on the page]. We tested it at [date and time].

Could you help us check the following?

1. Is there a firewall or CDN in front of the site, and whose is it?
2. Which rule blocks connections from Tor? Did we ask for it, or is it
   the service's default?
3. Can articles be opened up for reading, while logins and the admin
   area keep their current protection?

Settings are described here: https://anoni.net/en/join/allow-tor-readers/

Please note down the current settings before changing anything, so that
we can go back if needed. Thank you.
```

## Reading and logging in, treated separately

Reading an article and logging in to the admin area carry different risks, so they can have different settings. The Tor Project's [advice for site operators](https://support.torproject.org/abuse/i-want-to-ban-tor/) also suggests starting with distinctions inside the site, such as allowing only registered users to post.

| Feature | Suggestion |
|---|---|
| Front page, articles, images, RSS | Open, with no verification |
| Site search | Open, with rate limiting |
| Comments, submissions, contact forms | Open, with moderation or rate limiting |
| Member login and sign-up | Open, with verification and rate limiting |
| Admin area | Can stay blocked |

If editors or reporters need to reach the admin area over Tor, do not block it entirely. Protect the accounts with two-step verification instead.

## Settings

The examples use WordPress, with its login page at `/wp-login.php` and admin area at `/wp-admin`. Substitute your own paths for other systems.

!!! info "What we tested"

    We tested the Cloudflare and nginx settings on 14 December 2026, using Cloudflare's Pro plan. The AWS and Google Cloud settings are based on official documentation and have not been tested.

### Cloudflare

First find out which feature is blocking the connection. In the dashboard, open the Events tab under Analytics and filter by the country `Tor`. The "Service" field shows which feature handled the connection. Events are [kept for 31 days](https://developers.cloudflare.com/waf/analytics/security-events/) and may be sampled, so not every one will appear.

Cloudflare's rules classify Tor as a country, with the code [`T1`](https://developers.cloudflare.com/waf/tools/ip-access-rules/parameters/). To require verification only on the login page and admin area, add a custom rule with the action Managed Challenge:

```text
(ip.src.country eq "T1" and
  (http.request.uri.path eq "/wp-login.php" or
   (starts_with(http.request.uri.path, "/wp-admin") and
    http.request.uri.path ne "/wp-admin/admin-ajax.php")))
```

`admin-ajax.php` is excluded because some themes and plugins use it on ordinary pages.

If you already have a rule that blocks Tor, delete or disable it. If someone else set it up and you would rather not change it, add a rule with the action Skip ahead of it, and select the option to skip the remaining custom rules:

```text
(ip.src.country eq "T1" and
  not http.request.uri.path in {"/wp-login.php" "/wp-comments-post.php"} and
  (not starts_with(http.request.uri.path, "/wp-admin") or
   http.request.uri.path eq "/wp-admin/admin-ajax.php"))
```

Tor readers can then see articles and images, while the original rule still blocks the login page, the admin area and comment submission. To open comments as well, remove `"/wp-comments-post.php"`.

If it is the Security Level that blocks readers, select Security Level and Browser Integrity Check in the same Skip rule. We tested this with the site in Under Attack mode, the strictest setting. With the rule in place, Tor readers could open articles directly and the login page still asked for verification.

Bot Fight Mode on the free plan [cannot be skipped with a Skip rule](https://developers.cloudflare.com/waf/custom-rules/skip/). If the Service field shows Bot Fight Mode, the options are to turn it off or to move to Super Bot Fight Mode on a paid plan.

### AWS

AWS WAF (its web application firewall) has a ready-made rule group called [`AWSManagedRulesAnonymousIpList`](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-ip-rep.html). Once applied, it blocks Tor, proxies and other anonymous sources by default.

The same group includes `HostingProviderIPList`, which blocks connections from data centres. Many Tor exit nodes run in data centres, so if you change only the first rule, readers may still be unable to open the site.

Instead, add a [scope-down statement](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-scope-down-statements.html) to the whole group so that it only checks requests whose path starts with `/wp-login.php` or `/wp-admin`, excluding `/wp-admin/admin-ajax.php`. Article pages then no longer pass through the group.

This also lets other anonymous sources and data-centre connections read articles. Before applying it, you can set the rules' action to Count, which counts requests without blocking them, and look at a few days of numbers first.

### Google Cloud

The [Tor exit node list](https://docs.cloud.google.com/armor/docs/threat-intel) in Cloud Armor, Google Cloud's firewall service, requires an Enterprise subscription and takes effect only if you add a rule that uses it. Check whether your security policy contains this:

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes')
```

If it does, change the condition so that it applies only to the login page and admin area:

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes') &&
request.path.lower().urlDecode().matches('^/(wp-login|wp-admin)') &&
!request.path.endsWith('/admin-ajax.php')
```

The official documentation has no example that combines these conditions. Run the rule in [preview mode](https://docs.cloud.google.com/armor/docs/security-policy-overview) first, and apply it once the logs show the results you expect.

### nginx

If your site uses nginx (web server software) directly, without a CDN, the likely cause is a blocklist that includes Tor exit nodes. Check your `deny` directives and `geo` blocks, and the lists used by your firewall and fail2ban.

To keep the admin area blocked after removing that list, you can use the [exit node list](https://check.torproject.org/torbulkexitlist) the Tor Project publishes. Convert it to nginx's configuration format:

```bash
curl -sf https://check.torproject.org/torbulkexitlist \
  | grep -E '^[0-9.]+$' | sed 's/$/ 1;/' > /etc/nginx/tor-exits.conf
```

Then add this to the `http` block:

```nginx
geo $is_tor {
    default 0;
    include /etc/nginx/tor-exits.conf;
}

map "$is_tor:$uri" $tor_blocked {
    default 0;
    "1:/wp-admin/admin-ajax.php" 0;
    "~^1:/(wp-login\.php|wp-admin)" 1;
}
```

Finally, add one line to the site's `server` block, check it with `nginx -t`, and reload:

```nginx
if ($tor_blocked) { return 403; }
```

Exit nodes change, so update the list regularly. It currently contains only IPv4 addresses. If your site supports IPv6, exit nodes connecting over IPv6 are not covered.

!!! warning "If there is a CDN in front of nginx"

    nginx will receive the CDN's IP address and the settings above will have no effect. Restore the reader's IP address first with `real_ip_header` and `set_real_ip_from`, or make the change in the CDN.

## Sites with comments

Opening a site to Tor may raise the worry that anonymous comments will increase beyond what the staff can manage. The Tor Project's advice does not cover comment moderation, so this section is our own suggestion.

Reading and commenting can be decided separately. If you are short of people, open up reading first and leave the limits on comments as they are. Tor readers can still read your articles.

If you want to open comments too, WordPress has several options in its [discussion settings](https://wordpress.org/documentation/article/settings-discussion-screen/). They apply to everyone who comments:

- **Approve every comment**: nothing appears until an administrator approves it, which suits sites with few comments
- **Trust previous commenters**: a first comment needs approval, and later ones from the same email address do not
- **Require login**: only registered users can comment
- **Limit links**: comments with too many links are held for review, which cuts down on link spam
- **Close comments on old articles**: fewer pages to look after

When dealing with harassment, judge by the content and the account, and do not rely on blocking IP addresses alone. Many people share one Tor exit node. After a block, the person responsible can switch circuits and comment again, while other readers on the same node are affected.

Sites running nginx can also limit the rate. The settings below allow all Tor readers together up to 10 comments a minute and reject bursts beyond that. Other readers are not affected:

```nginx
# http block, after the geo block from the previous section
map "$is_tor:$request_method:$uri" $tor_comment_key {
    default "";
    "1:POST:/wp-comments-post.php" tor;
}
limit_req_zone $tor_comment_key zone=tor_comments:1m rate=10r/m;

# server block
limit_req zone=tor_comments burst=5 nodelay;
limit_req_status 429;
```

During heavy harassment, you can close comments to Tor temporarily and keep the articles open.

## After opening up

1. Open the front page and an article in Tor Browser over at least three circuits; no verification page should appear
2. Open the login page and confirm that it still asks for verification or is blocked
3. Use an ordinary browser to confirm that the site, logins and comments all work

For the next month, check the firewall logs once a week and compare how many requests from Tor go to the login page and how many are for articles. Compare spam comments and failed logins with the numbers from before the change too.

If abuse does appear, adjust the feature being abused, for example by limiting comments or logins, and keep the articles open.

## Related reading

- [Taiwanese news sites you can read over Tor](docs:tools/taiwan-news-over-tor/): a list for readers of sites that open over Tor
- [Onion Service Setup Guide](/join/setup-onion-service/): add an onion version of your site, so readers do not need an exit node
- [Checking and responding to a critical vulnerability on your organisation's website](/join/org-website-vulnerability/): confirming the security of your site with contractors and hosts
- [Join the discussion](/join/): if you run into problems with the settings, ask in our channels
