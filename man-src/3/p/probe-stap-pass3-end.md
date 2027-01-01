---
title: "probe::stap.pass3.end(3)"
name: "probe-stap-pass3-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass3-end/"
description: "probe::stap.pass3.end – Finished stap pass3 (translation to C)"
---

<p>probe::stap.pass3.end – Finished stap pass3 (translation to C)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass3.end </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass3.end fires just before the jump to cleanup if s.last_pass = 3</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
