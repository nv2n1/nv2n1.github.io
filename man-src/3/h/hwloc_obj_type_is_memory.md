---
title: "hwloc_obj_type_is_memory(3)"
name: "hwloc_obj_type_is_memory"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_type_is_memory/"
description: "hwlocality_helper_types – Kinds of object Type"
---

<p>hwlocality_helper_types – Kinds of object Type</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_obj_type_is_normal (hwloc_obj_type_t type)
int hwloc_obj_type_is_io (hwloc_obj_type_t type)
int hwloc_obj_type_is_memory (hwloc_obj_type_t type)
int hwloc_obj_type_is_cache (hwloc_obj_type_t type)
int hwloc_obj_type_is_dcache (hwloc_obj_type_t type)
int hwloc_obj_type_is_icache (hwloc_obj_type_t type)</code></pre><h2>Detailed Description</h2>
<p>Each object type is either Normal (i.e. <b>hwloc_obj_type_is_normal()</b> returns 1), or Memory (i.e. <b>hwloc_obj_type_is_memory()</b> returns 1) or I/O (i.e. <b>hwloc_obj_type_is_io()</b> returns 1) or Misc (i.e. equal to <b>HWLOC_OBJ_MISC</b>). It cannot be of more than one of these kinds.</p>

<p>See also Object Kind in <b>Terms and Definitions</b>.</p> <h2>Function Documentation</h2> <h3>int hwloc_obj_type_is_cache (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is a CPU Cache (Data, Unified or Instruction). Memory-side caches are not CPU caches.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a Cache, 0 otherwise.</p> <h3>int hwloc_obj_type_is_dcache (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is a CPU Data or Unified Cache. Memory-side caches are not CPU caches.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a CPU Data or Unified Cache, 0 otherwise.</p> <h3>int hwloc_obj_type_is_icache (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is a CPU Instruction Cache,. Memory-side caches are not CPU caches.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a CPU Instruction Cache, 0 otherwise.</p> <h3>int hwloc_obj_type_is_io (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is I/O. I/O objects are objects attached to their parents in the I/O children list. This current includes Bridges, PCI and OS devices.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a I/O object, 0 otherwise.</p> <h3>int hwloc_obj_type_is_memory (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is Memory. Memory objects are objects attached to their parents in the Memory children list. This current includes NUMA nodes and Memory-side caches.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a Memory object, 0 otherwise.</p> <h3>int hwloc_obj_type_is_normal (<b>hwloc_obj_type_t</b> type)</h3>
<p>Check whether an object type is Normal. Normal objects are objects of the main CPU hierarchy (Machine, Package, Core, PU, CPU caches, etc.), but they are not NUMA nodes, I/O devices or Misc objects.</p>

<p>They are attached to parent as Normal children, not as Memory, I/O or Misc children.</p>

<p><b>Returns</b></p>
<p>1 if an object of type type is a Normal object, 0 otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
