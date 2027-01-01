---
title: "ares_freeaddrinfo(3)"
name: "ares_freeaddrinfo"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_freeaddrinfo/"
description: "ares_freeaddrinfo – Free addrinfo structure allocated by ares functions"
---

<p>ares_freeaddrinfo – Free addrinfo structure allocated by ares functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
void ares_freeaddrinfo(struct ares_addrinfo *ai)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_freeaddrinfo</b> function frees a <b>struct ares_addrinfo</b> returned in <i>result</i> of <b>ares_addrinfo_callback</b></p> <h2>SEE ALSO</h2>
<p><b>ares_getaddrinfo</b>(3),</p>
