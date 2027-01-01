---
title: "probe::stap.system.spawn(3)"
name: "probe-stap-system-spawn"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-system-spawn/"
description: "probe::stap.system.spawn – stap spawned new process"
---

<p>probe::stap.system.spawn – stap spawned new process</p> <h2>SYNOPSIS</h2>
<pre><code>stap.system.spawn </code></pre><h2>VALUES</h2>
<p><i>pid</i></p>
<p>the pid of the spawned process</p>
<p><i>ret</i></p>
<p>the return value from posix_spawn</p> <h2>DESCRIPTION</h2>
<p>Fires just after the call to posix_spawn.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
