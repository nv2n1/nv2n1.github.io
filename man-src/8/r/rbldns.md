---
title: "rbldns(8)"
name: "rbldns"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbldns/"
description: "rbldns – an IP-address-listing DNS server"
---

<p>rbldns – an IP-address-listing DNS server</p>
 <h2>DESCRIPTION</h2>
<p><b>rbldns</b> is an IP-address-listing DNS server. It accepts iterative DNS queries from hosts around the Internet asking about various IP addresses. It provides responses showing whether the addresses are on a locally configured list, such as RBL or DUL.</p>
 <h2>Configuration</h2>
<p>Normally <b>rbldns</b> is set up by the <b>rbldns-conf</b>(8) program.</p>
<p><b>rbldns</b> runs chrooted in the directory specified by the <i>$ROOT</i> environment variable, under the uid and gid specified by the <i>$UID</i> and <i>$GID</i> environment variables.</p>
<p><b>rbldns</b> listens for incoming UDP packets addressed to port 53 of <i>$IP</i>. It does not listen for TCP queries.</p>
<p><b>rbldns</b> handles domains of the form <i>d.c.b.a.<i>base</i></i> <i>where</i> <i>a.b.c.d</i> is the IP address in question and <i>base</i> is given by the <i>$BASE</i> environment variable.</p>
<p><b>rbldns</b> rejects inverse queries, non-Internet-class queries, truncated packets, packets that contain anything other than a single query, query types other than A, TXT, or *, and queries for domains outside <i>$BASE</i>. It looks up other queries inside <i>data.cdb</i>, a binary file created by <b>rbldns-data</b>(8).</p>
 <h2>SEE ALSO</h2>
<p>rbldns-conf(8), rbldns-data(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
