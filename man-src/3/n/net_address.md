---
title: "NET_Address(3)"
name: "net_address"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net_address/"
description: "NET_Address – Opaque representation of a computer-readable network address."
---

<p>NET_Address – Opaque representation of a computer-readable network address.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;SDL3_net/SDL_net.h&gt;
typedef struct NET_Address NET_Address;</code></pre><h2>DESCRIPTION</h2>
<p>This is an opaque datatype, to be treated by the app as a handle.</p>
<p>SDL_net uses these to identify other servers; you use them to connect to a remote machine, and you use them to find out who connected to you. They are also used to decide what network interface to use when creating a server.</p>
<p>These are intended to be protocol-independent; a given address might be for IPv4, IPv6, or something more esoteric. SDL_net attempts to hide the differences.</p>
 <h2>AVAILABILITY</h2>
<p>This datatype is available since SDL_net 3.0.0.</p>
 <h2>SEE ALSO</h2>
<p><b>NET_ResolveHostname</b>(3), <b>NET_GetLocalAddresses</b>(3), <b>NET_CompareAddresses</b>(3)</p>
