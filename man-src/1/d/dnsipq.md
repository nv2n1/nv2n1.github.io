---

title: "dnsipq(1)"
name: "dnsipq"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsipq/"
description: "dnsipq – dns lookup tool"
---

<p>dnsipq – dns lookup tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsipq [ udn ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsipq</b> feeds the name <i>udn</i> through <b>qualification</b>(5). It prints the fully qualified domain name and IP addresses on a single line. If the fully qualified domain name does not exist, <b>dnsipq</b> prints no addresses. You can list several <i>udn</i>s; <b>dnsipq</b> prints each result on a separate line.</p>
<p>Normally <b>dnsipq</b> exits 0. If <b>dnsipq</b> encounters a temporary problem that prevents it from determining the list of IP addresses, it prints an error message and exits 111.</p>
 <h2>SEE ALSO</h2>
<p>qualification(5), <a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
