---
title: "probe::stap.pass4(3)"
name: "probe-stap-pass4"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass4/"
description: "probe::stap.pass4 – Starting stap pass4 (compile C code into kernel module)"
---

<p>probe::stap.pass4 – Starting stap pass4 (compile C code into kernel module)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass4 </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass4 fires just after the call to <b>gettimeofday</b>, just before the call to compile_pass.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
