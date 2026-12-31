---

title: "dnsqr(1)"
name: "dnsqr"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsqr/"
description: "dnsqr – asks for records of type t under the domain name fqdn"
---

<p>dnsqr – asks for records of type <i>t</i> under the domain name <i>fqdn</i></p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsqr t fqdn</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsqr</b> asks for records of type <i>t</i> under the domain name <i>fqdn</i>. It prints the results in a human-readable format, more compact than the <i>dig</i> output format.</p>
<p><i>t</i> may be a name or number. Currently recognized names: <i>any</i>, <i>a</i>, <i>ns</i>, <i>mx</i>, <i>ptr</i>, <i>txt</i>, <i>cname</i>, <i>soa</i>, <i>hinfo</i>, <i>rp</i>, <i>sig</i>, <i>key</i>, <i>aaaa</i>, <i>axfr</i>. Note that, if you want to perform a zone transfer, you should use <b>axfr-get</b>(8), not <b>dnsqr axfr.</b></p>
<p><b>dnsqr</b> is available in djbdns 1.01 and above.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1), <a href="/docs/linux/man/1-tinydns-get/">tinydns-get</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
