---
title: "probe::vm.kmalloc_node(3)"
name: "probe-vm-kmalloc_node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-kmalloc_node/"
description: "probe::vm.kmalloc_node – Fires when kmalloc_node is requested"
---

<p>probe::vm.kmalloc_node – Fires when kmalloc_node is requested</p> <h2>SYNOPSIS</h2>
<pre><code>vm.kmalloc_node </code></pre><h2>VALUES</h2>
<p><i>gfp_flag_name</i></p>
<p>type of kmemory to allocate(in string format)</p>
<p><i>bytes_req</i></p>
<p>requested Bytes</p>
<p><i>ptr</i></p>
<p>pointer to the kmemory allocated</p>
<p><i>bytes_alloc</i></p>
<p>allocated Bytes</p>
<p><i>caller_function</i></p>
<p>name of the caller function</p>
<p><i>call_site</i></p>
<p>address of the function caling this kmemory function</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>gfp_flags</i></p>
<p>type of kmemory to allocate</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
