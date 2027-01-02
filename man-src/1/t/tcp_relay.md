---
title: "tcp_relay(1)"
name: "tcp_relay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcp_relay/"
description: "tcp_relay – a tcp relay"
---

<p>tcp_relay – a tcp relay</p> <h2>SYNOPSIS</h2>
<pre><code>tcp_relay -p port [-s] -h host ... remotehost[:port]</code></pre><h2>DESCRIPTION</h2>
<p>For more details, read the source.</p> <h2>OPTIONS</h2>
<p><b>-p port</b></p>
<p>The port tcp_relay will listen for connections on.</p><p><b>-s</b></p><p>If this option is given, only a single connection at a time will be handled. Otherwise tcp_relay will fork a new copy of itself for each incoming connection and go on to accept new connections.</p><p><b>-h host</b></p><p>Connections from this host will be allowed. Several of these may be supplied.</p> <h2>AUTHOR</h2>
<p>This software is Copyright 1996 by Karl-Johan Johnsson.</p>
