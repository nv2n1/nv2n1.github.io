---

title: "dnsname(1)"
name: "dnsname"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsname/"
description: "dnsname – does a reverse lookup for the IP address"
---

<p>dnsname – does a reverse lookup for the IP address</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsname a.b.c.d</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsname</b> does a reverse lookup for the IP address <i>a.b.c.d</i>. It prints the first domain name for that address. If no domain names are listed in DNS, <b>dnsname</b> prints a blank line. You can list several IP addresses; <b>dnsname</b> prints each result on a separate line.</p>
<p>There is also a <b><a href="/docs/linux/man/1-dnsfilter/">dnsfilter</a></b>(1) program that reads IP addresses from its input and performs many reverse lookups in parallel.</p>
<p>Normally <b>dnsname</b> exits 0. If <b>dnsname</b> encounters a temporary problem that prevents it from determining the domain name, it prints an error message and exits 111.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
