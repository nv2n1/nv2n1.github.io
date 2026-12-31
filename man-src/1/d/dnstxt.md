---

title: "dnstxt(1)"
name: "dnstxt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnstxt/"
description: "dnstxt – prints the TXT record of fqdn"
---

<p>dnstxt – prints the TXT record of fqdn</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnstxt fqdn</code></pre><h2>DESCRIPTION</h2>
<p><b>dnstxt</b> prints the TXT record of <i>fqdn</i> on a single line. If there is no TXT record, <b>dnstxt</b> prints a blank line.</p>
<p>Normally <b>dnstxt</b> exits 0. If <b>dnstxt</b> encounters a temporary problem that prevents it from determining the TXT record, it prints an error message and exits 111.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
