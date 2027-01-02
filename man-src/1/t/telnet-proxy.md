---
title: "telnet-proxy(1)"
name: "telnet-proxy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-telnet-proxy/"
description: "telnet-proxy – create a TELNET debugging proxy"
---

<p>telnet-proxy – create a TELNET debugging proxy</p>
 <h2>SYNOPSIS</h2>
<pre><code>telnet-proxy &lt;remote address&gt; &lt;remote port&gt; &lt;local port&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>telnet-proxy</b> creates a single-connection proxy listening on <i>local port</i> which forwards connections to <i>remote address</i> on port <i>remote port</i>. All TELNET commands will be logged to <b>stdout</b> for debugging purposes.</p>
<p>Only a single active connection is allowed at any given time. However, after a client has disconnected, another client may connect through the proxy.</p>
<p><b>telnet-proxy</b> is capable of transparently decoding and reencoding streams compressed with MCCP2. It also includes specialized decoders and debug output for NEW-ENVIRON, TTYPE, ZMP, and MSSP subnegotiation commands.</p>
 <h2>SEE ALSO</h2>
<p><b>telnet-chatd</b>(1), <b>telnet-client</b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1)</p>
