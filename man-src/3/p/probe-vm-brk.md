---
title: "probe::vm.brk(3)"
name: "probe-vm-brk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-brk/"
description: "probe::vm.brk – Fires when a brk is requested (i.e. the heap will be resized)"
---

<p>probe::vm.brk – Fires when a brk is requested (i.e. the heap will be resized)</p> <h2>SYNOPSIS</h2>
<pre><code>vm.brk </code></pre><h2>VALUES</h2>
<p><i>address</i></p>
<p>the requested address</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>length</i></p>
<p>the length of the memory segment</p> <h2>CONTEXT</h2>
<p>The process calling brk.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
