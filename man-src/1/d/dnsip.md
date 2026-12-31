---

title: "dnsip(1)"
name: "dnsip"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsip/"
description: "dnsip – lookup IP addresses"
---

<p>dnsip – lookup IP addresses</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsip [ fqdn ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsip</b> resolves <i>fqdn</i> and prints the IP addresses of <i>fqdn</i> on a single line. If <i>fqdn</i> does not exist, <b>dnsip</b> prints a blank line. You can list several <i>fqdn</i>s; <b>dnsip</b> prints each result on a separate line.</p>
<p>Normally <b>dnsip</b> exits 0. If <b>dnsip</b> encounters a temporary problem that prevents it from determining the list of IP addresses, it prints an error message and exits 111. The same comments apply to the other programs described here.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
