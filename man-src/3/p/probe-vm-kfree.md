---
title: "probe::vm.kfree(3)"
name: "probe-vm-kfree"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-kfree/"
description: "probe::vm.kfree – Fires when kfree is requested"
---

<p>probe::vm.kfree – Fires when kfree is requested</p> <h2>SYNOPSIS</h2>
<pre><code>vm.kfree </code></pre><h2>VALUES</h2>
<p><i>ptr</i></p>
<p>pointer to the kmemory allocated which is returned by kmalloc</p>
<p><i>caller_function</i></p>
<p>name of the caller function.</p>
<p><i>call_site</i></p>
<p>address of the function calling this kmemory function</p>
<p><i>name</i></p>
<p>name of the probe point</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
