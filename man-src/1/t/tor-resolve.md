---

title: "tor-resolve(1)"
name: "tor-resolve"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tor-resolve/"
description: "tor-resolve – resolve a hostname to an IP address via tor"
---

<p>tor-resolve – resolve a hostname to an IP address via tor</p> <h2>SYNOPSIS</h2>
<pre><code>tor-resolve [-4|-5] [-v] [-x] [-p socksport]
    hostname [sockshost[:socksport]]</code></pre><h2>DESCRIPTION</h2>
<p><b>tor-resolve</b> is a simple script to connect to a SOCKS proxy that knows about the SOCKS RESOLVE command, hand it a hostname, and return an IP address.</p>
<p>By default, <b>tor-resolve</b> uses the Tor server running on 127.0.0.1 on SOCKS port 9050. If this isn’t what you want, you should specify an explicit <i>sockshost</i> and/or <i>socksport</i> on the command line.</p> <h2>OPTIONS</h2>
<p><b>-v</b></p>
<p>Display verbose output.</p>
<p><b>-x</b></p>
<p>Perform a reverse lookup: get the PTR record for an IPv4 address.</p>
<p><b>-5</b></p>
<p>Use the SOCKS5 protocol. (Default)</p>
<p><b>-4</b></p>
<p>Use the SOCKS4a protocol rather than the default SOCKS5 protocol. Doesn’t support reverse DNS.</p>
<p><b>-p</b> <i>socksport</i></p>
<p>Override the default SOCKS port without setting the hostname.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tor/">tor</a></b>(1), <b><a href="/docs/linux/man/1-torify/">torify</a></b>(1).</p>
<p>For protocol details, see: https://spec.torproject.org/socks-extensions</p> <h2>AUTHOR</h2>
<p><b>Peter Palfrader</b></p>
<p>Author.</p>
