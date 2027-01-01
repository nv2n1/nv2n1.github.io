---
title: "probe::stap.system.return(3)"
name: "probe-stap-system-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-system-return/"
description: "probe::stap.system.return – Finished a command from stap"
---

<p>probe::stap.system.return – Finished a command from stap</p> <h2>SYNOPSIS</h2>
<pre><code>stap.system.return </code></pre><h2>VALUES</h2>
<p><i>ret</i></p>
<p>a return code associated with running waitpid on the spawned process; a non-zero value indicates error</p> <h2>DESCRIPTION</h2>
<p>Fires just before the return of the stap_system function, after waitpid.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
