---
title: "sshmitm(8)"
name: "sshmitm"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sshmitm/"
description: "sshmitm – SSH monkey-in-the-middle"
---

<p>sshmitm – SSH monkey-in-the-middle</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>sshmitm [-d] [-I] [-p port] host [port]</p><h2>DESCRIPTION</h2><p><b>sshmitm</b> proxies and sniffs SSH traffic redirected by <a href="/docs/linux/man/8-dnsspoof/">dnsspoof</a>(8), capturing SSH password logins, and optionally hijacking interactive sessions. Only SSH protocol version 1 is (or ever will be) supported - this program is far too evil already.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Enable verbose debugging output.</dd> 
<dt><b>-I</b></dt> 
<dd>Monitor / hijack an interactive session.</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>Specify the local port to listen on.</dd> 
<dt><i>host</i></dt> 
<dd>Specify the remote host to relay connections to.</dd> 
<dt><i>port</i></dt> 
<dd>Specify the remote port to relay connections to.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8), <a href="/docs/linux/man/8-dnsspoof/">dnsspoof</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
