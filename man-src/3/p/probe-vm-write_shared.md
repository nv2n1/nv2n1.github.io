---
title: "probe::vm.write_shared(3)"
name: "probe-vm-write_shared"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-write_shared/"
description: "probe::vm.write_shared – Attempts at writing to a shared page"
---

<p>probe::vm.write_shared – Attempts at writing to a shared page</p> <h2>SYNOPSIS</h2>
<pre><code>vm.write_shared </code></pre><h2>VALUES</h2>
<p><i>address</i></p>
<p>the address of the shared write</p>
<p><i>name</i></p>
<p>name of the probe point</p> <h2>CONTEXT</h2>
<p>The context is the process attempting the write.</p> <h2>DESCRIPTION</h2>
<p>Fires when a process attempts to write to a shared page. If a copy is necessary, this will be followed by a vm.write_shared_copy.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
