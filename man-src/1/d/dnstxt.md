---

title: "dnstxt(1)"
name: "dnstxt"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnstxt/"
description: "dnstxt [ OPTIONS ] <domain-name> [<domain-name> …]"
---

<dl>
<dt><code>dnstxt</code> [<code>OPTIONS</code>] &lt;domain-name&gt; [&lt;domain-name&gt; &#8230;]</dt>
</dl>
<h2>DESCRIPTION</h2>
<p> <code>dnstxt</code> accepts a list of fully qualified domain names, queries and displays TXT records for each of them. Each record is displayed on a separate line. </p>
<p> A TXT record is used to store any human readable text. Lately it has been known to store binary data such as Sender Policy Framework(SPF) details or opportunistic encryption details etc. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h --help</code></dt>
<dd>
&nbsp;print this help</dd>
<dt><code>-v --version</code></dt>
<dd>
&nbsp;print version information </dd>
</dl>
<h2>BUGS</h2>
<p> Report bugs to &lt;pj.pandit [at] yahoo.co.in&gt; </p>
<h2>Manual Author</h2>
<p> Prasad J Pandit </p>
