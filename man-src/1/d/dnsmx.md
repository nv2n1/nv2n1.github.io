---
title: "dnsmx(1)"
name: "dnsmx"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsmx/"
description: "dnsmx – prints the MX records of fqdn"
---

<p>dnsmx – prints the MX records of fqdn</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsmx fqdn</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsmx</b> prints the MX records of <i>fqdn</i>. If there are no MX records, <b>dnsmx</b> prints an artificial MX record, simulating the behavior of MTAs.</p>
<p>Normally <b>dnsmx</b> exits 0. If <b>dnsmx</b> encounters a temporary problem that prevents it from determining the list of MX records, it prints an error message and exits 111.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
