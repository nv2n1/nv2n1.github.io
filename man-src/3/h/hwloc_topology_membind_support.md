---

title: "hwloc_topology_membind_support(3)"
name: "hwloc_topology_membind_support"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_membind_support/"
description: "hwloc_topology_membind_support"
---

<p>hwloc_topology_membind_support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned char set_thisproc_membind unsigned char get_thisproc_membind unsigned char set_proc_membind unsigned char get_proc_membind unsigned char set_thisthread_membind unsigned char get_thisthread_membind unsigned char set_area_membind unsigned char get_area_membind unsigned char alloc_membind unsigned char firsttouch_membind unsigned char bind_membind unsigned char interleave_membind unsigned char nexttouch_membind unsigned char migrate_membind unsigned char get_area_memlocation unsigned char weighted_interleave_membind</p><h2>Detailed Description</h2>
<p>Flags describing actual memory binding support for this topology.</p>
<p>A flag may be set even if the feature isn't supported in all cases (e.g. binding to random sets of non-contiguous objects).</p> <h2>Field Documentation</h2> <h3>unsigned char hwloc_topology_membind_support::alloc_membind</h3>
<p>Allocating a bound memory area is supported.</p> <h3>unsigned char hwloc_topology_membind_support::bind_membind</h3>
<p>Bind policy is supported.</p> <h3>unsigned char hwloc_topology_membind_support::firsttouch_membind</h3>
<p>First-touch policy is supported.</p> <h3>unsigned char hwloc_topology_membind_support::get_area_membind</h3>
<p>Getting the binding of a given memory area is supported.</p> <h3>unsigned char hwloc_topology_membind_support::get_area_memlocation</h3>
<p>Getting the last NUMA nodes where a memory area was allocated is supported</p> <h3>unsigned char hwloc_topology_membind_support::get_proc_membind</h3>
<p>Getting the binding of a whole given process is supported.</p> <h3>unsigned char hwloc_topology_membind_support::get_thisproc_membind</h3>
<p>Getting the binding of the whole current process is supported.</p> <h3>unsigned char hwloc_topology_membind_support::get_thisthread_membind</h3>
<p>Getting the binding of the current thread only is supported.</p> <h3>unsigned char hwloc_topology_membind_support::interleave_membind</h3>
<p>Interleave policy is supported.</p> <h3>unsigned char hwloc_topology_membind_support::migrate_membind</h3>
<p>Migration flags is supported.</p> <h3>unsigned char hwloc_topology_membind_support::nexttouch_membind</h3>
<p>Next-touch migration policy is supported.</p> <h3>unsigned char hwloc_topology_membind_support::set_area_membind</h3>
<p>Binding a given memory area is supported.</p> <h3>unsigned char hwloc_topology_membind_support::set_proc_membind</h3>
<p>Binding a whole given process is supported.</p> <h3>unsigned char hwloc_topology_membind_support::set_thisproc_membind</h3>
<p>Binding the whole current process is supported.</p> <h3>unsigned char hwloc_topology_membind_support::set_thisthread_membind</h3>
<p>Binding the current thread only is supported.</p> <h3>unsigned char hwloc_topology_membind_support::weighted_interleave_membind</h3>
<p>Weighted interleave policy is supported.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
