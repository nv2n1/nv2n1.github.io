---
title: "probe::stap.pass4.end(3)"
name: "probe-stap-pass4-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass4-end/"
description: "probe::stap.pass4.end – Finished stap pass4 (compile C code into kernel module)"
---

<p>probe::stap.pass4.end – Finished stap pass4 (compile C code into kernel module)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass4.end </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass4.end fires just before the jump to cleanup if s.last_pass = 4</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
