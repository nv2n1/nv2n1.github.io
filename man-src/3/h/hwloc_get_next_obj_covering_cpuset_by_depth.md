---

title: "hwloc_get_next_obj_covering_cpuset_by_depth(3)"
name: "hwloc_get_next_obj_covering_cpuset_by_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_next_obj_covering_cpuset_by_depth/"
description: "hwlocality_helper_find_covering – Finding Objects covering at least CPU set"
---

<p>hwlocality_helper_find_covering – Finding Objects covering at least CPU set</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_obj_t hwloc_get_child_covering_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_t parent)
hwloc_obj_t hwloc_get_obj_covering_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set)
hwloc_obj_t hwloc_get_next_obj_covering_cpuset_by_depth (hwloc_topology_t topology, hwloc_const_cpuset_t set, int depth, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_next_obj_covering_cpuset_by_type (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_type_t type, hwloc_obj_t prev)</code></pre> <h2>Function Documentation</h2> <h3><b>hwloc_obj_t</b> hwloc_get_child_covering_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_t</b> parent) [inline]</h3>
<p>Get the child covering at least CPU set set.</p>
<p><b>Returns</b></p>
<p>the child that covers the set entirely.</p>
<p>NULL if no child matches or if set is empty.</p> <p><b>Note</b></p>
<p>This function cannot work if parent does not have a CPU set (I/O or Misc objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_covering_cpuset_by_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, int depth, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Iterate through same-depth objects covering at least CPU set set. The next invokation should pass the previous return value in prev so as to obtain the next object covering at least another part of set.</p>

<p><b>Returns</b></p>
<p>the first object at depth depth covering at least part of CPU set set if object prev is NULL.</p>
<p>the next one if prev is not NULL.</p>

<p>NULL if there is no next object.</p> <p><b>Note</b></p>
<p>This function cannot work if objects at the given depth do not have CPU sets (I/O or Misc objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_covering_cpuset_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_type_t</b> type, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Iterate through same-type objects covering at least CPU set set. The next invokation should pass the previous return value in prev so as to obtain the next object of type type covering at least another part of set.</p>

<p><b>Returns</b></p>
<p>the first object of type type covering at least part of CPU set set if object prev is NULL.</p>
<p>the next one if prev is not NULL.</p>

<p>NULL if there is no next object.</p>

<p>NULL if there is no depth for the given type.</p>

<p>NULL if there are multiple depths for the given type, the caller should fallback to <b>hwloc_get_next_obj_covering_cpuset_by_depth()</b>.</p> <p><b>Note</b></p>
<p>This function cannot work if objects of the given type do not have CPU sets (I/O or Misc objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_obj_covering_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set) [inline]</h3>
<p>Get the lowest object covering at least CPU set set.</p>
<p><b>Returns</b></p>
<p>the lowest object covering the set entirely.</p>
<p>NULL if no object matches or if set is empty.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
