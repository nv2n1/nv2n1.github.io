---
title: "dnscache(8)"
name: "dnscache"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnscache/"
description: "dnscache – a DNS cache."
---

<p>dnscache – a DNS cache.</p>
 <h2>DESCRIPTION</h2>
<p>This is a reference page. For tutorial information, see the instructions for <br/> <b>workstations</b> (http://cr.yp.to/djbdns/run-cache.html), <br/> <b>home computers</b> (http://cr.yp.to/djbdns/run-cache-home.html), <br/> <b>external caches</b> (http://cr.yp.to/djbdns/run-cache-x.html), or <br/> <b>upgrading from BIND</b> (http://cr.yp.to/djbdns/run-cache-bind-1.html).</p>
<p><b>dnscache</b> accepts recursive DNS queries from local clients such as web browsers and mail transfer agents. It collects responses from remote DNS servers. It caches the responses to save time later.</p>
 <h2>Configuration</h2>
<p>Normally <b>dnscache</b> is set up by the <b>dnscache-conf</b>(8) program.</p>
<p><b>dnscache</b> runs chrooted in the directory specified by the <i>$ROOT</i> environment variable, under the uid and gid specified by the <i>$UID</i> and <i>$GID</i> environment variables.</p>
<p><b>dnscache</b> listens for incoming UDP packets and TCP connections addressed to port 53 of <i>$IP</i>. Typically <i>$IP</i> is <i>127.0.0.1</i>, but it can also be an externally accessible IP address.</p>
<p><b>dnscache</b> accepts a packet or connection from IP address <i>1.2.3.4</i> if it sees a file named <i>ip/1.2.3.4</i> or <i>ip/1.2.3</i> or <i>ip/1.2</i> or <i>ip/1</i>.</p>
<p><b>dnscache</b> sends outgoing packets from high ports of <i>$IPSEND</i>. Typically <i>$IPSEND</i> is <i>0.0.0.0</i>, meaning the machine's primary IP address.</p>
<p><b>dnscache</b> reads a seed, up to 128 bytes, from standard input, and passes the seed to dns_random_init.</p>
<p><b>dnscache</b> reads a list of dotted-decimal root server IP addresses, one address per line, from <i>servers/@</i>. It also scans the <i>servers</i> directory for server IP addresses for other domains. If there are addresses listed in <i>servers/moon.af.mil</i>, for example, then <b>dnscache</b> will send queries for <i>anything.moon.af.mil</i> to those addresses, and will not cache records for <i>anything.moon.af.mil</i> from outside servers such as the root servers.</p>
<p>Versions 1.03 and above: If <i>$FORWARDONLY</i> is set, <b>dnscache</b> treats <i>servers/@</i> as a list of IP addresses for other caches, not root servers. It forwards queries to those caches the same way that a client does, rather than contacting a chain of servers according to NS records.</p>
 <h2>Memory use</h2>
<p><b>dnscache</b> uses a fixed-size table, under 256K, to keep track of as many as 200 simultaneous UDP queries and 20 simultaneous TCP connections. It also dynamically allocates memory, usually just a few bytes but occasionally much more, for each active query. If it runs out of memory handling a query, it discards that query.</p>
<p><b>dnscache</b> asks the operating system to reserve a 128K buffer for bursts of incoming UDP queries. In versions 1.03 and above, if a new UDP query arrives when <b>dnscache</b> is already handling 200 simultaneous UDP queries, <b>dnscache</b> drops the oldest query. If a new TCP connection arrives when <b>dnscache</b> is already handling 20 simultaneous TCP connections, <b>dnscache</b> drops the oldest connection.</p>
<p><b>dnscache</b> uses a fixed-size cache, as controlled by the <i>$CACHESIZE</i> environment variable. Roughly 5% of the cache is used for a hash table. The rest is used for cache entries (including 8-byte Y2038-compliant expiration times):</p>

<dl> 
<dt>o</dt> 
<dd>A sets. 22 bytes plus 4 bytes per address plus the length of the owner name.</dd> 
<dt>o</dt> 
<dd>NS sets or PTR sets or CNAME sets. 22 bytes plus the length of the owner name and all the data names.</dd> 
<dt>o</dt> 
<dd>MX sets. 22 bytes plus 2 bytes per MX plus the length of all the names.</dd> 
<dt>o</dt> 
<dd>Other record sets. 22 bytes plus 2 bytes per record plus the length of all the data strings plus the length of the owner name.</dd> 
<dt>o</dt> 
<dd>Nonexistent domain or server failure. 22 bytes plus the length of the owner name.  </dd>
</dl>
<p>Sets larger than 8192 bytes are not cached.</p>
<p><b>dnscache</b> does not exit when it runs out of space in its cache; it simply removes the oldest entries to make more space.</p>
 <h2>Resolution and caching policies</h2>
<p><b>dnscache</b> relies on a configured list of root name servers. In contrast, BIND starts from a ``hint file'' listing name servers, and asks those name servers where the root name servers are.</p>
<p><b>dnscache</b> does not cache (or pass along) records outside the server's bailiwick; those records could be poisoned. Records for <i>foo.dom</i>, for example, are accepted only from the root servers, the <i>dom</i> servers, and the <i>foo.dom</i> servers.</p>
<p><b>dnscache</b> does not bypass its cache to obtain glue from the additional section of a response. In particular, it will not use glue outside the server's bailiwick, or glue with TTL 0, or glue that violates other caching policies.</p>
<p><b>dnscache</b> caches records for at most a week. It interprets TTLs above 2147483647 as 0.</p>
<p><b>dnscache</b> does not cache SOA records. However, it does use SOA TTLs to determine cache times (up to an hour) for zero-record responses and nonexistent domains.</p>
 <h2>Responses to DNS clients</h2>
<p><b>dnscache</b>'s responses are generally much smaller than BIND's responses. They do not include authority records (NS records of the source name servers and SOA records for negative answers) or additional records (A records relevant to NS or MX records). When the answer section is truncated by UDP length limits, it is eliminated entirely.</p>
<p><b>dnscache</b> tries to prevent local users from snooping on other local users. It discards non-recursive queries; it discards inverse queries; and it discards zone-transfer requests. If <i>$HIDETTL</i> is set, <b>dnscache</b> always uses a TTL of 0 in its responses. In versions before 1.03, <b>dnscache</b> always uses a TTL of 0 in its responses.</p>
<p>According to RFC 1035, the AA bit ``specifies that the responding name server is an authority for the domain name in question section.''</p>
<p><b>dnscache</b> is not an authority for any domain names.</p>
<p><b>dnscache</b> never sets the AA bit (except in NXDOMAIN responses, as required by RFC 2308, to work around a common client bug). In contrast, BIND often sets AA for positive responses even when it is not an authority for the domain name. (This appears to have been fixed in BIND 9.)</p>
 <h2>Repeated IP addresses</h2>
<p>If a server sends <b>dnscache</b> a repeated IP address, <b>dnscache</b> passes the repeated IP address along to the client. The server's behavior violates RFC 2181, section 5.5, but there are reasonable uses of repeated IP addresses for load balancing, so <b>dnscache</b> does not go out of its way to remove repetitions when they occur.</p>
<p>A widespread BIND server bug (apparently fixed in BIND 9.1) can unintentionally produce repeated IP addresses. Here is an example from one of the BIND company's servers (now fixed):</p>
<p> <br/> % dnsq a ns-ext.vix.com ns-ext.vix.com <br/> 1 ns-ext.vix.com: <br/> 117 bytes, 1+1+2+2 records, response, authoritative, noerror <br/> query: 1 ns-ext.vix.com <br/> answer: ns-ext.vix.com 3600 A 204.152.184.64 <br/> authority: vix.com 3600 NS ns-ext.vix.com <br/> authority: vix.com 3600 NS ns1.gnac.com <br/> additional: ns-ext.vix.com 3600 A 204.152.184.64 <br/> additional: ns1.gnac.com 130768 A 209.182.195.77</p>
<p>This BIND bug is the most common reason for users to see repeated IP addresses from <b>dnscache</b>.</p>
 <h2>Special names</h2>
<p><b>dnscache</b> handles <i>localhost</i> internally, giving it an A record of 127.0.0.1.</p>
<p><b>dnscache</b> handles <i>1.0.0.127.in-addr.arpa</i> internally, giving it a PTR record of <i>localhost</i>.</p>
<p><b>dnscache</b> handles dotted-decimal domain names internally, giving (e.g.) the domain name <i>192.48.96.2</i> an A record of <i>192.48.96.2</i>.</p>
 <h2>SEE ALSO</h2>
<p>dnscache-conf(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
