---
title: "sockaddr_un(3)"
name: "sockaddr_un"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockaddr_un/"
description: "sockaddr_un – UNIX domain socket address"
---

<p>sockaddr_un – UNIX domain socket address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/un.h&gt;
struct sockaddr_un {
    sa_family_t  sun_family;  /* Address family */
    char         sun_path[];  /* Socket pathname */
};</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>sockaddr_un</i></dt> 
<dd>Describes a UNIX domain socket address.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b>sockaddr</b>(3)</p>
