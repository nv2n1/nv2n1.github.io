---
title: "pogg-http(1)"
name: "pogg-http"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pogg-http/"
description: "pogg-http – send HTTP OGG streams"
---

<p><b>pogg-http</b> - send HTTP OGG streams</p> <h2>SYNOPSIS</h2>
<pre><code>pogg-http [ -s address ] [ -p port ] [ -t ttl ] [ -q ] [ -k http_k ] [ -n http_n ] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>pogg-http</b> is a streaming server sending ogg data using the HTTP protocol. It sends the <i>files</i> in the order given on the command-line. Use the filename <i>-</i> to stream from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-s address</dt> 
<dd>Specify the address to listen to (default 0.0.0.0).</dd> 
<dt>-p port</dt> 
<dd>Specify the port to listen to (default 8000).</dd> 
<dt>-q</dt> 
<dd>Don't output any information on standard error.</dd> 
<dt>-c clients</dt> 
<dd>Specify the maximal number of clients (default 16).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pogg-http -p 8989 -c 32 bla.ogg</dt> 
<dd>Send the file <i>bla.ogg</i> using the HTTP protocol, accepting connections on the port 8989. The server will accept a maximum of 32 connections.</dd>
</dl> <h2>AUTHORS</h2>
<p>Manuel Odendahl &lt;manuel@bl0rg.net&gt;, Florian Wesch &lt;dividuum@bl0rg.net&gt;</p>
