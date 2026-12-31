---
title: "webspy(8)"
name: "webspy"
section: "8"
letter: "w"
url: "/docs/linux/man/8-webspy/"
description: "webspy – display sniffed URLs in Netscape in real-time"
---

<p>webspy – display sniffed URLs in Netscape in real-time</p> <h2>SYNOPSIS</h2>
<pre><code></code></pre><p>webspy [-i interface | -p pcapfile] host</p><h2>DESCRIPTION</h2><p><b>webspy</b> sends URLs sniffed from a client to your local Netscape browser for display, updated in real-time (as the target surfs, your browser surfs along with them, automagically). Netscape must be running on your local X display ahead of time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i </b><i>interface</i></dt> 
<dd>Specify the interface to listen on.</dd> 
<dt><b>-p </b><i>pcapfile</i></dt> 
<dd>Process packets from the specified PCAP capture file instead of the network.</dd> 
<dt><i>host</i></dt> 
<dd>Specify the web client to spy on.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-dsniff/">dsniff</a>(8)</p> <h2>AUTHOR</h2>
<pre>Dug Song &lt;dugsong@monkey.org&gt;</pre>
