---
title: "probe::tcp.setsockopt.return(3)"
name: "probe-tcp-setsockopt-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-setsockopt-return/"
description: "probe::tcp.setsockopt.return – Return from setsockopt"
---

<p>probe::tcp.setsockopt.return – Return from <b>setsockopt</b></p> <h2>SYNOPSIS</h2>
<pre><code>tcp.setsockopt.return </code></pre><h2>VALUES</h2>
<p><i>ret</i></p>
<p>Error code (0: no error)</p>
<p><i>name</i></p>
<p>Name of this probe</p> <h2>CONTEXT</h2>
<p>The process which calls setsockopt</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
