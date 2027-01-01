---
title: "walldns(8)"
name: "walldns"
section: "8"
letter: "w"
url: "/docs/linux/man/8-walldns/"
description: "walldns – a reverse DNS wall"
---

<p>walldns – a reverse DNS wall</p>
 <h2>DESCRIPTION</h2>
<p><b>walldns</b> is a reverse DNS wall. It accepts iterative DNS queries for <i>in-addr.arpa</i> domains from hosts around the Internet, and supplies generic responses that avoid revealing local host information.</p>
<p>For example, <b>walldns</b> provides a PTR record for <i>4.3.2.1.in-addr.arpa</i> showing <i>4.3.2.1.in-addr.arpa</i> as the name of IP address <i>1.2.3.4</i>, and a matching A record showing <i>1.2.3.4</i> as the IP address of <i>4.3.2.1.in-addr.arpa</i>.</p>
 <h2>Configuration</h2>
<p>Normally <b>walldns</b> is set up by the <b>walldns-conf</b>(8) program.</p>
<p><b>walldns</b> runs chrooted in the directory specified by the <i>$ROOT</i> environment variable, under the uid and gid specified by the <i>$UID</i> and <i>$GID</i> environment variables.</p>
<p><b>walldns</b> listens for incoming UDP packets addressed to port 53 of <i>$IP</i>. It does not listen for TCP queries.</p>
 <h2>Further details</h2>
<p><b>walldns</b> rejects inverse queries, non-Internet-class queries, truncated packets, packets that contain anything other than a single question, queries for domains outside <i>in-addr.arpa</i>, and request types other than A, PTR, and *.</p>
<p><b>walldns</b> does not include NS or SOA records with its responses.</p>
<p><b>walldns</b> uses TTLs slightly over one week.</p>
 <h2>SEE ALSO</h2>
<p>walldns-conf(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
