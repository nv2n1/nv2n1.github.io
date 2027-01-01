---
title: "probe::stap.pass2.end(3)"
name: "probe-stap-pass2-end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-pass2-end/"
description: "probe::stap.pass2.end – Finished stap pass2 (elaboration)"
---

<p>probe::stap.pass2.end – Finished stap pass2 (elaboration)</p> <h2>SYNOPSIS</h2>
<pre><code>stap.pass2.end </code></pre><h2>VALUES</h2>
<p><i>session</i></p>
<p>the systemtap_session variable s</p> <h2>DESCRIPTION</h2>
<p>pass2.end fires just before the jump to cleanup if s.last_pass = 2</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
