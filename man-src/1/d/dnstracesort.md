---
title: "dnstracesort(1)"
name: "dnstracesort"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnstracesort/"
description: "dnstrace – dns lookup tool"
---

<p>dnstrace – dns lookup tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnstrace t fqdn r</code></pre><h2>DESCRIPTION</h2>
<p><b>dnstrace</b> searches for all DNS servers that can affect the resolution of records of type <i>t</i> under the domain name <i>fqdn</i>, starting from the root server <i>r</i>. You can list more than one root server.</p>
<p><b>dnstrace</b> uses the standard DNS resolution algorithm, but follows all possible paths in the algorithm. It prints all responses it receives from DNS servers; it also prints warnings about slow servers, dead servers, misdelegated (``lame'') servers, and misformatted packets. <b>dnstrace</b> is similar in spirit to DOC and dnswalk but is much more effective than those tools at debugging resolution problems.</p>
<p>In versions 1.03 and above: You can pipe <b>dnstrace</b> through <b>dnstracesort</b>(1) for human-friendly output. <b>dnstrace</b> can take a long time to run, so standard procedure is to save its output in a file:</p>
<p> <br/> dnstrace any www.aol.com a.root-servers.net &gt; AOL &amp;</p>
<p>Then you can run <b>dnstracesort</b>(1) to see the results so far:</p>
<p> <br/> dnstracesort &lt; AOL | less</p>
<p>The <b>dnstracesort</b>(1) output uses <i>ul</i> codes for boldface and underline; these codes are displayed properly by <b><a href="/docs/linux/man/1-less/">less</a></b>(1).</p>
<p>Beware that, as of January 2001, <b>dnstrace</b> produces more than 5 megabytes of output for the complete trace of cr.yp.to starting from all the root servers. It ends up sending more than 6000 queries to more than 200 different servers.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), <a href="/docs/linux/man/1-less/">less</a>(1), <a href="/docs/linux/man/1-tinydns-get/">tinydns-get</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
