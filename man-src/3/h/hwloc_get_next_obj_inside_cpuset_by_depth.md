---

title: "hwloc_get_next_obj_inside_cpuset_by_depth(3)"
name: "hwloc_get_next_obj_inside_cpuset_by_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_next_obj_inside_cpuset_by_depth/"
description: "hwlocality_helper_find_inside – Finding Objects inside a CPU set"
---

<p>hwlocality_helper_find_inside – Finding Objects inside a CPU set</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_obj_t hwloc_get_first_largest_obj_inside_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set)
int hwloc_get_largest_objs_inside_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_t *restrict objs, int max)
hwloc_obj_t hwloc_get_next_obj_inside_cpuset_by_depth (hwloc_topology_t topology, hwloc_const_cpuset_t set, int depth, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_next_obj_inside_cpuset_by_type (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_type_t type, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_obj_inside_cpuset_by_depth (hwloc_topology_t topology, hwloc_const_cpuset_t set, int depth, unsigned idx)
hwloc_obj_t hwloc_get_obj_inside_cpuset_by_type (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_type_t type, unsigned idx)
unsigned hwloc_get_nbobjs_inside_cpuset_by_depth (hwloc_topology_t topology, hwloc_const_cpuset_t set, int depth)
int hwloc_get_nbobjs_inside_cpuset_by_type (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_type_t type)
int hwloc_get_obj_index_inside_cpuset (hwloc_topology_t topology, hwloc_const_cpuset_t set, hwloc_obj_t obj)</code></pre> <h2>Function Documentation</h2> <h3><b>hwloc_obj_t</b> hwloc_get_first_largest_obj_inside_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set) [inline]</h3>
<p>Get the first largest object included in the given cpuset set.</p>
<p><b>Returns</b></p>
<p>the first object that is included in set and whose parent is not.</p>
<p>NULL if no such object exists.</p> <p>This is convenient for iterating over all largest objects within a CPU set by doing a loop getting the first largest object and clearing its CPU set from the remaining CPU set.</p> <h3>int hwloc_get_largest_objs_inside_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_t</b> *restrict objs, int max)</h3>
<p>Get the set of largest objects covering exactly a given cpuset set.</p>
<p><b>Returns</b></p>
<p>the number of objects returned in objs.</p>
<p>-1 if no set of objects may cover that cpuset.</p> <h3>unsigned hwloc_get_nbobjs_inside_cpuset_by_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, int depth) [inline]</h3>
<p>Return the number of objects at depth depth included in CPU set set.</p>
<p><b>Returns</b></p>
<p>the number of objects.</p>
<p>0 if the depth is invalid.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects at the given depth do not have CPU sets (I/O or Misc objects).</p> <h3>int hwloc_get_nbobjs_inside_cpuset_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_type_t</b> type) [inline]</h3>
<p>Return the number of objects of type type included in CPU set set.</p>
<p><b>Returns</b></p>
<p>the number of objects.</p>
<p>0 if there are no objects of that type in the topology.</p>

<p>-1 if there are multiple levels of objects of that type, the caller should fallback to <b>hwloc_get_nbobjs_inside_cpuset_by_depth()</b>.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects of the given type do not have CPU sets (I/O objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_inside_cpuset_by_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, int depth, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Return the next object at depth depth included in CPU set set. The next invokation should pass the previous return value in prev so as to obtain the next object in set.</p>

<p><b>Returns</b></p>
<p>the first object at depth depth included in set if prev is NULL.</p>
<p>the next object at depth depth included in set if prev is not NULL.</p>

<p>NULL if there is no next object.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects at the given depth do not have CPU sets (I/O or Misc objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_inside_cpuset_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_type_t</b> type, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Return the next object of type type included in CPU set set. The next invokation should pass the previous return value in prev so as to obtain the next object in set.</p>

<p><b>Returns</b></p>
<p>the first object of type type included in set if prev is NULL.</p>
<p>the next object of type type included in set if prev is not NULL.</p>

<p>NULL if there is no next object.</p>

<p>NULL if there is no depth for the given type.</p>

<p>NULL if there are multiple depths for the given type, the caller should fallback to <b>hwloc_get_next_obj_inside_cpuset_by_depth()</b>.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects of the given type do not have CPU sets (I/O or Misc objects).</p> <h3>int hwloc_get_obj_index_inside_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_t</b> obj) [inline]</h3>
<p>Return the logical index among the objects included in CPU set set. Consult all objects in the same level as obj and inside CPU set set in the logical order, and return the index of obj within them. If set covers the entire topology, this is the logical index of obj. Otherwise, this is similar to a logical index within the part of the topology defined by CPU set set.</p>

<p><b>Returns</b></p>
<p>the logical index among the objects included in the set if any.</p>
<p>-1 if the object is not included in the set.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if obj does not have CPU sets (I/O objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_obj_inside_cpuset_by_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, int depth, unsigned idx) [inline]</h3>
<p>Return the (logically) idx -th object at depth depth included in CPU set set.</p>
<p><b>Returns</b></p>
<p>the object if any, NULL otherwise.</p>
<p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects at the given depth do not have CPU sets (I/O or Misc objects).</p> <h3><b>hwloc_obj_t</b> hwloc_get_obj_inside_cpuset_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> set, <b>hwloc_obj_type_t</b> type, unsigned idx) [inline]</h3>
<p>Return the idx -th object of type type included in CPU set set.</p>
<p><b>Returns</b></p>
<p>the object if any.</p>
<p>NULL if there is no such object.</p>

<p>NULL if there is no depth for given type.</p>

<p>NULL if there are multiple depths for given type, the caller should fallback to <b>hwloc_get_obj_inside_cpuset_by_depth()</b>.</p> <p><b>Note</b></p>
<p>Objects with empty CPU sets are ignored (otherwise they would be considered included in any given set).</p>
<p>This function cannot work if objects of the given type do not have CPU sets (I/O or Misc objects).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
