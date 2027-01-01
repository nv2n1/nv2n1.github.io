---
title: "probe::stap.pass1.end(3)"
name: "probe-stap-pass1-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass1-end/"
description: "probe::stap.pass1.end – Finished stap pass1 (parsing scripts)"
---

<p>probe::stap.pass1.end – Finished stap pass1 (parsing scripts)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass1.end </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass1.end fires just before the jump to cleanup if s.last_pass = 1.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
