---
title: "probe::stap.pass1a(3)"
name: "probe-stap-pass1a"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass1a/"
description: "probe::stap.pass1a – Starting stap pass1 (parsing user script)"
---

<p>probe::stap.pass1a – Starting stap pass1 (parsing user script)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass1a </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass1a fires just after the call to <b>gettimeofday</b>, before the user script is parsed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
