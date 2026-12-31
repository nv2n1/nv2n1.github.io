---

title: "tinydns-get(1)"
name: "tinydns-get"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tinydns-get/"
description: "tinydns-get – is like dnsq(1), but obtains its results from data.cdb in the current directory"
---

<p>tinydns-get – is like <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), but obtains its results from data.cdb in the current directory</p>
 <h2>SYNOPSIS</h2>
<pre><code>tinydns-get t fqdn [ ip ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tinydns-get</b> is like <b><a href="/docs/linux/man/1-dnsq/">dnsq</a></b>(1), but obtains its results from <i>data.cdb</i> in the current directory, in exactly the same way that <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) and <b><a href="/docs/linux/man/8-axfrdns/">axfrdns</a></b>(8) obtain results from <i>data.cdb</i> in their root directories. If <i>ip</i> is provided, it simulates the results of a query from IP address <i>ip</i>; this matters if <i>data.cdb</i> differentiates among clients in different locations.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
