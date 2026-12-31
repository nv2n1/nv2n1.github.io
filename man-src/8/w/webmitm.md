---
title: "webmitm(8)"
name: "webmitm"
section: "8"
letter: "w"
url: "/docs/linux/man/8-webmitm/"
description: "webmitm – HTTP / HTTPS monkey-in-the-middle"
---

<p>webmitm – HTTP / HTTPS monkey-in-the-middle</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>webmitm [-d] [host]</p><h2>DESCRIPTION</h2><p><b>webmitm</b> transparently proxies and sniffs HTTP / HTTPS traffic redirected by <a href="/docs/linux/man/8-dnsspoof/">dnsspoof</a>(8), capturing most &quot;secure&quot; SSL-encrypted webmail logins and form submissions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable debugging mode. May be specified multiple times to greater effect.</dd> 
<dt><b>host</b></dt> 
<dd>Specify a host to proxy to. If none given, only requests containing an HTTP/1.1 Host: header or absolute URI will be relayed transparently.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>webmitm.crt</i></dt> 
<dd>SSL certificate</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-dnsspoof/">dnsspoof</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
