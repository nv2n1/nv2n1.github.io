---
title: "rbldns-data(8)"
name: "rbldns-data"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rbldns-data/"
description: "rbldns-data – data tool for rbldns"
---

<p>rbldns-data – data tool for rbldns</p>
 <h2>DESCRIPTION</h2>
<p><b>rbldns-data</b> reads an IP address list from a file named <i>data</i> in the current directory. It creates <i>data.cdb</i> in a binary format designed for fast access by <b><a href="/docs/linux/man/8-rbldns/">rbldns</a></b>(8). It may also create some other files with names beginning with <i>data</i>.</p>
<p><b>rbldns-data</b> updates <i>data.cdb</i> atomically, so you can use it safely while <b><a href="/docs/linux/man/8-rbldns/">rbldns</a></b>(8) is running. If anything goes wrong with the creation of <i>data.cdb</i>, <b>rbldns-data</b> stops and leaves the old <i>data.cdb</i> in place.</p>
 <h2>Data format</h2>
<p><i>ip</i></p>
<p>The IP address <i>ip</i> is on the list.</p>
<p><i>ip/<i>n</i></i></p>
<p>All IP addresses that share the first <i>n</i> bits of the IP address <i>ip</i> are on the list. For example, <i>1.2.3.0/24</i> means all <i>1.2.3.*</i> addresses. <i>n</i> must be at least 8, and all bits past the <i>n</i>th in <i>ip</i> must be 0.</p>
<p>:<i>a:<i>txt</i></i></p>
<p>DNS queries for addresses on the list will receive an A record of <i>a</i> and a TXT record of <i>txt</i>. Typically <i>a</i> is <i>127.0.0.2</i> and <i>txt</i> is a pointer to a web page about the list.</p>
<p>If <i>txt</i> ends with <i>$</i>, <b><a href="/docs/linux/man/8-rbldns/">rbldns</a></b>(8) replaces the <i>$</i> with the IP address.</p>
<p>#<i>comment</i></p>
<p>Comment line. The line is ignored.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-rbldns/">rbldns</a>(8)</p>
<p>http://cr.yp.to/djbdns.html</p>
