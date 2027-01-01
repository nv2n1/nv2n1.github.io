---
title: "probe::stap.pass3(3)"
name: "probe-stap-pass3"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass3/"
description: "probe::stap.pass3 – Starting stap pass3 (translation to C)"
---

<p>probe::stap.pass3 – Starting stap pass3 (translation to C)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass3 </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass3 fires just after the call to <b>gettimeofday</b>, just before the call to translate_pass.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
