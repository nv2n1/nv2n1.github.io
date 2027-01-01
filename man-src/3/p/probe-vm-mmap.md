---
title: "probe::vm.mmap(3)"
name: "probe-vm-mmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-mmap/"
description: "probe::vm.mmap – Fires when an mmap is requested"
---

<p>probe::vm.mmap – Fires when an mmap is requested</p> <h2>SYNOPSIS</h2>
<pre><code>vm.mmap </code></pre><h2>VALUES</h2>
<p><i>address</i></p>
<p>the requested address</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>length</i></p>
<p>the length of the memory segment</p> <h2>CONTEXT</h2>
<p>The process calling mmap.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
