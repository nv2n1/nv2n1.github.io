---
title: "testmxlookup(1)"
name: "testmxlookup"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testmxlookup/"
description: "testmxlookup – Look up mail servers for a domain"
---

<p>testmxlookup – Look up mail servers for a domain</p> <h2>SYNOPSIS</h2>
<p>testmxlookup [@ip-address | --dnssec | --udpsize n | --sts | --sts-override=mode | --sts-purge] {domain}</p><p>testmxlookup {--sts-expire | --sts-cache-disable | --sts-cache-enable | --sts-cache-enable=size}</p><h2>DESCRIPTION</h2>
<p><b>testmxlookup</b> reports the names and IP addresses of mail servers that receive mail for the <i>domain</i>, as well as the <i>domain</i>'s published STS policy. This is useful in diagnosing mail delivery problems.</p>
<p><b>testmxlookup</b> sends a DNS MX query for the specified domain, followed by A/AAAA queries, if needed. <b>testmxlookup</b> lists the hostname and the IP address of every mail server, and its MX priority. The domain's strict transport security (STS) policy status, if one is published, precedes the mail server list.</p> <h3>DIAGNOSTICS</h3>
<p>The error message “Hard error” indicates that the domain does not exist, or does not have any mail servers. The error message &quot;Soft error&quot; indicates a temporary error condition (usually a network failure of some sorts, or the local DNS server is down).</p>
<p>“STS: testing” or “STS: enforcing” preceding the list of mail servers indicates that the domain publishes an STS policy. “ERROR: STS Policy verification failed” appearing after an individual mail server indicates that the mail server's name does not meet the domain's STS policy.</p>
<p>“STS: testing” or “STS: enforcing” by itself, with no further messages, indicates that all listed mail servers comply with the listed STS policy. If you are attempting to install your own STS policy this is a simple means of checking its validity.</p> <h3>OPTIONS</h3>
<p>@ip-address</p>
<p>Specify the DNS server's IP address, where to send the DNS query to, overriding the default DNS server addresses read from /etc/resolv.conf.</p><p>“ip-address” must be a literal, numeric, IP address.</p> <p>--dnssec</p>
<p>Enable the DNSSEC extension. If the DNS server has DNSSEC enabled, and the specified domain's DNS records are signed, the list of IP addresses is suffixed by “(DNSSEC)”, indicating a signed response.</p><p>This is a diagnostic option. Older DNS servers may respond with an error, to a DNSSEC query.</p> <p>--udpsize <i>n</i></p>
<p>Specify that <i>n</i> is the largest UDP packet size that the DNS server may send. This option is only valid together with “--dnssec”. If “--dnssec” always returns an error, try “--udpsize 512” (the default setting is 1280 bytes, which is adequate for Ethernet, but other kinds of networks may impose lower limits).</p>
<p>--sts</p>
<p>Do not issue an MX query, and display the domain's raw STS policy file.</p>
<p>--sts-cache-disable</p>
<p>Turn off STS lookups, checking, and verification. STS is enabled by default, but requires that a global systemwide list of SSL certificate authorities is available, and that <b>TLS_TRUSTCERTS</b> is specified in /etc/courier/courierd. STS can be disabled, if needed.</p>
<p>--sts-cache-enable</p>
<p>Reenable STS lookups, checking, and verification, and set the size of the internal cache to its default value. Specify “=size” to enable and set a non-default cache size, a positive value indicating the approximate number of most recent domains whose STS policies get cached internally.</p>
<p>--sts-override=<i>policy</i></p>
<p>Override the domain's STS enforcement mode. <i>policy</i> is one of: “none”, “testing”, or “enforce”, and overrides the cached domain STS policy setting.</p>
<p><br/>
<b>Note</b>
<br/>
This is a diagnostic or a testing tool. Courier may eventually purge the cached policy setting, or the domain can update its policy, replacing the overridden setting.</p> <p>--sts-purge</p>
<p>Remove the domain's cached STS policy, and retrieve and cache the domain's policy, again.</p>
<p>--sts-expire</p>
<p>Execute Courier's STS policy expiration process. Nothing happens unless /var/lib/courier/sts's size exceeds the configured cache size setting. The oldest cached policy files get removed to bring the cache size down to its maximum size.</p> <h3>STRICT TRANSPORT SECURITY</h3>
<p>Courier automatically downloads and caches domains' STS policy files by default, in an internal cache with a default size of 1000 domains.</p>

<p><br/>
<b>Note</b>
</p><p>The cache size setting is approximate. Courier purges stale cache entries periodically, and the size of the cache can temporarily exceed its set size, by as much as a factor of two. /var/lib/courier/sts must be owned by courier:courier, and uses one file per mail domain. The maximum cache size depends on the capabilities of the underlying filesystem.</p>
<p><b>testmxlookup</b> must be executed with sufficient privileges to access the cache directory (by root, or by courier). Without sufficient privileges <b>testmxlookup</b> still attempts to use the cache directory even without write permissions on it, as long as it's accessible, and attempts to download the STS policy for a domain that's not already cached; but, of course, won't be able to save the downloaded policy in the cache directory.</p>
 <h2>SEE ALSO</h2>
<p><b></b><b>courier</b>(8)[1], <b>RFC 1035</b>[2], <b>RFC 8461</b>[3].</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>https://www.courier-mta.org/courier.html</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 1035</dd>
</dl>
<p>https://datatracker.ietf.org/doc/html/rfc1035</p>
<dl> 
<dt> 3.</dt> 
<dd>RFC 8461</dd>
</dl>
<p>https://datatracker.ietf.org/doc/html/rfc8461</p>
