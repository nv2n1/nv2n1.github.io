---

title: "dnsfilter(1)"
name: "dnsfilter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsfilter/"
description: "dnsfilter – reverse-resolves IP addresses, converting them to host names."
---

<p>dnsfilter – reverse-resolves IP addresses, converting them to host names.</p>
 <h2>SYNOPSIS</h2>
<pre><code>dnsfilter [ opts ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dnsfilter</b> reads a series of lines from stdin, converts an IP address to a host name at the beginning of each line, and prints the results to stdout.</p>
<p>If a line does not begin with an IP address, <b>dnsfilter</b> leaves the line alone. If an IP address does not have a host name listed in DNS, <b>dnsfilter</b> leaves the line alone. If an IP address has a host name listed in DNS, <b>dnsfilter</b> inserts an equals sign and the host name before the first space or tab in the line. If a DNS lookup fails temporarily, <b>dnsfilter</b> inserts a colon and a dash-separated error message before the first space or tab in the line.</p>
<p>While <b>dnsfilter</b> is looking up an address in DNS, it reads ahead in the input and looks for more addresses to look up in parallel.</p>
 <h2>OPTIONS</h2>
<p><i>opts</i> is a series of getopt-style options:</p>

<dl> 
<dt><b>-c <i>n</i></b></dt> 
<dd>Do at most <i>n</i> DNS queries in parallel. Default: 10.  </dd> 
<dt><b>-l <i>n</i></b></dt> 
<dd>Read ahead at most <i>n</i> lines. Default: 1000.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dnsip/">dnsip</a>(1), <a href="/docs/linux/man/1-dnsipq/">dnsipq</a>(1), <a href="/docs/linux/man/1-dnsname/">dnsname</a>(1), dnsmx(1), <a href="/docs/linux/man/1-dnstxt/">dnstxt</a>(1), <a href="/docs/linux/man/1-dnsqr/">dnsqr</a>(1), <a href="/docs/linux/man/1-dnsq/">dnsq</a>(1), <a href="/docs/linux/man/1-dnstrace/">dnstrace</a>(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
