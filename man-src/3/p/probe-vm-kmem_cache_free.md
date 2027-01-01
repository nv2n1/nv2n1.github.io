---
title: "probe::vm.kmem_cache_free(3)"
name: "probe-vm-kmem_cache_free"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-kmem_cache_free/"
description: "probe::vm.kmem_cache_free – Fires when kmem_cache_free is requested"
---

<p>probe::vm.kmem_cache_free – Fires when kmem_cache_free is requested</p> <h2>SYNOPSIS</h2>
<pre><code>vm.kmem_cache_free </code></pre><h2>VALUES</h2>
<p><i>caller_function</i></p>
<p>Name of the caller function.</p>
<p><i>call_site</i></p>
<p>Address of the function calling this kmemory function</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>ptr</i></p>
<p>Pointer to the kmemory allocated which is returned by kmem_cache</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
