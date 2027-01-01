---
title: "tinydns(8)"
name: "tinydns"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinydns/"
description: "tinydns – a DNS server."
---

<p>tinydns – a DNS server.</p>
 <h2>DESCRIPTION</h2>
<p><b>tinydns</b> accepts iterative DNS queries from hosts around the Internet, and responds with locally configured information.</p>
 <h2>Configuration</h2>
<p>This is a reference page. For tutorial information, see the instructions for <br/> <b>running a DNS server</b> (http://cr.yp.to/djbdns/run-server.html).</p>
<p>Normally <b>tinydns</b> is set up by the <b>tinydns-conf</b>(8) program.</p>
<p><b>tinydns</b> runs chrooted in the directory specified by the <i>$ROOT</i> environment variable, under the uid and gid specified by the <i>$UID</i> and <i>$GID</i> environment variables.</p>
<p><b>tinydns</b> listens for incoming UDP packets addressed to port 53 of <i>$IP</i>. It does not listen for TCP queries.</p>
<p><b>tinydns</b> answers queries as specified by <i>data.cdb</i>, a binary file created by <b>tinydns-data</b>(8).</p>
 <h2>Further details</h2>
<p><b>tinydns</b> rejects zone-transfer requests, inverse queries, non-Internet-class queries, truncated packets, and packets that contain anything other than a single query.</p>
<p><b>tinydns</b>, like BIND, includes NS records with answers to most queries. This increases DNS packet sizes, but it draws queries away from parent servers, and reduces the frequency of long DNS delays. With the default <b>tinydns-data</b>(8) cache times, a client that uses a normal record at least once every day will always have the corresponding NS records cached and will never have to talk to parent servers.</p>
 <h2>SEE ALSO</h2>
<p>tinydns-conf(8), tinydns-data(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
