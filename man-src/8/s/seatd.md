---
title: "seatd(8)"
name: "seatd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-seatd/"
description: "seatd – A seat management daemon"
---

<p>seatd – A seat management daemon</p> <h2>SYNOPSIS</h2>
<pre><code>seatd [options]</code></pre><h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-n &lt;fd&gt;</b></p>
<p>FD to notify readiness on. A single newline will be written and the fd closed when seatd is ready to serve requests. This is compatible with s6's notification protocol.</p>
<p><b>-u &lt;user&gt;</b></p>
<p>User to own the seatd socket.</p>
<p><b>-g &lt;group&gt;</b></p>
<p>Group to own the seatd socket.</p>
<p><b>-l &lt;loglevel&gt;</b></p>
<p>Log-level to use. Must be one of debug, info, error or silent. Defaults to error.</p>
<p><b>-v</b></p>
<p>Show the version number and quit.</p> <h2>DESCRIPTION</h2>
<p>seatd provides central seat management, mediating access to shared resources such as displays and input devices in a multi-session, multi-seat environment.</p>
<p>seatd operates over a UNIX domain socket, with <b>libseat</b> providing the client-side of the protocol.</p>
<p>The location of the socket for seatd is set at compile-time.</p> <h2>ENVIRONMENT</h2>
<p><b>SEATD_VTBOUND</b></p>
<p>If set to &quot;0&quot;, the seat will not be bound to a VT.</p> <h2>SEE ALSO</h2>
<p>The libseat library, <b>&lt;libseat.h&gt;</b>, <b>seatd-launch</b>(1)</p> <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;, who is assisted by other open-source contributors. For more information about seatd development, see https://sr.ht/~kennylevinsen/seatd.</p>
