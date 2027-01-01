---
title: "probe::vm.kmem_cache_alloc_node(3)"
name: "probe-vm-kmem_cache_alloc_node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-kmem_cache_alloc_node/"
description: "probe::vm.kmem_cache_alloc_node – Fires when kmem_cache_alloc_node is requested"
---

<p>probe::vm.kmem_cache_alloc_node – Fires when kmem_cache_alloc_node is requested</p> <h2>SYNOPSIS</h2>
<pre><code>vm.kmem_cache_alloc_node </code></pre><h2>VALUES</h2>
<p><i>bytes_alloc</i></p>
<p>allocated Bytes</p>
<p><i>ptr</i></p>
<p>pointer to the kmemory allocated</p>
<p><i>bytes_req</i></p>
<p>requested Bytes</p>
<p><i>gfp_flag_name</i></p>
<p>type of kmemory to allocate(in string format)</p>
<p><i>gfp_flags</i></p>
<p>type of kmemory to allocate</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>call_site</i></p>
<p>address of the function calling this kmemory function</p>
<p><i>caller_function</i></p>
<p>name of the caller function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
