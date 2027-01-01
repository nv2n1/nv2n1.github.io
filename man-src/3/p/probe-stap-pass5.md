---
title: "probe::stap.pass5(3)"
name: "probe-stap-pass5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass5/"
description: "probe::stap.pass5 – Starting stap pass5 (running the instrumentation)"
---

<p>probe::stap.pass5 – Starting stap pass5 (running the instrumentation)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass5 </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass5 fires just after the call to <b>gettimeofday</b>, just before the call to run_pass.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
