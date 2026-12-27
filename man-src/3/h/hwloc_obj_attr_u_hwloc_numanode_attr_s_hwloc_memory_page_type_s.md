---
title: "hwloc_obj_attr_u_hwloc_numanode_attr_s_hwloc_memory_page_type_s(3)"
name: "hwloc_obj_attr_u_hwloc_numanode_attr_s_hwloc_memory_page_type_s"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_attr_u_hwloc_numanode_attr_s_hwloc_memory_page_type_s/"
description: "hwloc_obj_attr_u::hwloc_numanode_attr_s::hwloc_memory_page_type_s"
---

<p>hwloc_obj_attr_u::hwloc_numanode_attr_s::hwloc_memory_page_type_s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>hwloc_uint64_t size hwloc_uint64_t count</p><h2>Detailed Description</h2>
<p>Array of local memory page types, NULL if no local memory and page_types is 0.</p>
<p>The array is sorted by increasing size fields. It contains page_types_len slots.</p> <h2>Field Documentation</h2> <h3>hwloc_uint64_t hwloc_obj_attr_u::hwloc_numanode_attr_s::hwloc_memory_page_type_s::count</h3>
<p>Number of pages of this size.</p> <h3>hwloc_uint64_t hwloc_obj_attr_u::hwloc_numanode_attr_s::hwloc_memory_page_type_s::size</h3>
<p>Size of pages.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
