---
title: "probe::vm.write_shared_copy(3)"
name: "probe-vm-write_shared_copy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-write_shared_copy/"
description: "probe::vm.write_shared_copy – Page copy for shared page write"
---

<p>probe::vm.write_shared_copy – Page copy for shared page write</p> <h2>SYNOPSIS</h2>
<pre><code>vm.write_shared_copy </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>address</i></p>
<p>The address of the shared write</p>
<p><i>zero</i></p>
<p>boolean indicating whether it is a zero page (can do a clear instead of a copy)</p> <h2>CONTEXT</h2>
<p>The process attempting the write.</p> <h2>DESCRIPTION</h2>
<p>Fires when a write to a shared page requires a page copy. This is always preceded by a vm.write_shared.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
