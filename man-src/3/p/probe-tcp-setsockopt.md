---
title: "probe::tcp.setsockopt(3)"
name: "probe-tcp-setsockopt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-setsockopt/"
description: "probe::tcp.setsockopt – Call to setsockopt"
---

<p>probe::tcp.setsockopt – Call to <b>setsockopt</b></p> <h2>SYNOPSIS</h2>
<pre><code>tcp.setsockopt </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>optlen</i></p>
<p>Used to access values for <b>setsockopt</b></p>
<p><i>optname</i></p>
<p>TCP socket options (e.g. TCP_NODELAY, TCP_MAXSEG, etc)</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>optstr</i></p>
<p>Resolves optname to a human-readable format</p>
<p><i>sock</i></p>
<p>Network socket</p>
<p><i>level</i></p>
<p>The level at which the socket options will be manipulated</p> <h2>CONTEXT</h2>
<p>The process which calls setsockopt</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
