---

title: "dnsfilter(1)"
name: "dnsfilter"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnsfilter/"
description: "dnsfilter [ OPTIONS ]"
---

<dl>
<dt><code>dnsfilter</code> [<code>OPTIONS</code>]</dt>
</dl>
<h2>DESCRIPTION</h2>
<p> <code>dnsfilter</code> does the opposite of dnsip. It inverse queries the DNS to convert a given IP address to the corresponding host name. When a query returns the host name, <code>dnsfilter</code> prints the result as </p>
<p> &lt;ip-address&gt;=&lt;host-name&gt; </p>
<p> and in case of any error it goes like </p>
<p> &lt;ip-address&gt;:&lt;error-message&gt; </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-c &lt;number&gt;</code></dt>
<dd>
&nbsp;do&nbsp;&lt;number&gt;&nbsp;queries in parallel</dd>
<dt><code>-h --help</code></dt>
<dd>
&nbsp;print this help</dd>
<dt><code>-l &lt;number&gt;</code></dt>
<dd>
&nbsp;read ahead at most&nbsp;&lt;number&gt;&nbsp;lines</dd>
<dt><code>-v --version</code></dt>
<dd>
&nbsp;print version information </dd>
</dl>
<h2>BUGS</h2>
<p> Report bugs to &lt;pj.pandit [at] yahoo.co.in&gt; </p>
<h2>AUTHOR</h2>
<p> Prasad J Pandit </p>
