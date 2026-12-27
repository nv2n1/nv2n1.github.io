---
title: "hwloc_get_memory_parents_depth(3)"
name: "hwloc_get_memory_parents_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_memory_parents_depth/"
description: "hwlocality_levels – Object levels, depths and types"
---

<p>hwlocality_levels – Object levels, depths and types</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_get_type_depth_e { HWLOC_TYPE_DEPTH_UNKNOWN, HWLOC_TYPE_DEPTH_MULTIPLE, HWLOC_TYPE_DEPTH_NUMANODE, HWLOC_TYPE_DEPTH_BRIDGE, HWLOC_TYPE_DEPTH_PCI_DEVICE, HWLOC_TYPE_DEPTH_OS_DEVICE, HWLOC_TYPE_DEPTH_MISC, HWLOC_TYPE_DEPTH_MEMCACHE }</p><h3>Functions</h3><pre><code>int hwloc_topology_get_depth (hwloc_topology_t restrict topology)
int hwloc_get_type_depth (hwloc_topology_t topology, hwloc_obj_type_t type)
int hwloc_get_memory_parents_depth (hwloc_topology_t topology)
int hwloc_get_type_or_below_depth (hwloc_topology_t topology, hwloc_obj_type_t type)
int hwloc_get_type_or_above_depth (hwloc_topology_t topology, hwloc_obj_type_t type)
hwloc_obj_type_t hwloc_get_depth_type (hwloc_topology_t topology, int depth)
unsigned hwloc_get_nbobjs_by_depth (hwloc_topology_t topology, int depth)
int hwloc_get_nbobjs_by_type (hwloc_topology_t topology, hwloc_obj_type_t type)
hwloc_obj_t hwloc_get_root_obj (hwloc_topology_t topology)
hwloc_obj_t hwloc_get_obj_by_depth (hwloc_topology_t topology, int depth, unsigned idx)
hwloc_obj_t hwloc_get_obj_by_type (hwloc_topology_t topology, hwloc_obj_type_t type, unsigned idx)
hwloc_obj_t hwloc_get_next_obj_by_depth (hwloc_topology_t topology, int depth, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_next_obj_by_type (hwloc_topology_t topology, hwloc_obj_type_t type, hwloc_obj_t prev)</code></pre><h2>Detailed Description</h2>
<p>Be sure to see the figure in <b>Terms and Definitions</b> that shows a complete topology tree, including depths, child/sibling/cousin relationships, and an example of an asymmetric topology where one package has fewer caches than its peers.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_get_type_depth_e</b></h3>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TYPE_DEPTH_UNKNOWN </i></b></dt> 
<dd>No object of given type exists in the topology.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_MULTIPLE </i></b></dt> 
<dd>Objects of given type exist at different depth in the topology (only for Groups).</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_NUMANODE </i></b></dt> 
<dd>Virtual depth for NUMA nodes.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_BRIDGE </i></b></dt> 
<dd>Virtual depth for bridge object level.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_PCI_DEVICE </i></b></dt> 
<dd>Virtual depth for PCI device object level.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_OS_DEVICE </i></b></dt> 
<dd>Virtual depth for software device object level.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_MISC </i></b></dt> 
<dd>Virtual depth for Misc object.</dd> 
<dt><b><i>HWLOC_TYPE_DEPTH_MEMCACHE </i></b></dt> 
<dd>Virtual depth for MemCache object.</dd>
</dl> <h2>Function Documentation</h2> <h3><b>hwloc_obj_type_t</b> hwloc_get_depth_type (<b>hwloc_topology_t</b> topology, int depth)</h3>
<p>Returns the type of objects at depth depth. depth should between 0 and <b>hwloc_topology_get_depth()</b>-1, or a virtual depth such as <b>HWLOC_TYPE_DEPTH_NUMANODE</b>.</p>

<p><b>Returns</b></p>
<p>The type of objects at depth depth.</p>
<p>(<b>hwloc_obj_type_t</b>)-1 if depth depth does not exist.</p> <h3>int hwloc_get_memory_parents_depth (<b>hwloc_topology_t</b> topology)</h3>
<p>Return the depth of parents where memory objects are attached. Memory objects have virtual negative depths because they are not part of the main CPU-side hierarchy of objects. This depth should not be compared with other level depths.</p>

<p>If all Memory objects are attached to Normal parents at the same depth, this parent depth may be compared to other as usual, for instance for knowing whether NUMA nodes is attached above or below Packages.</p>

<p><b>Returns</b></p>
<p>The depth of Normal parents of all memory children if all these parents have the same depth. For instance the depth of the Package level if all NUMA nodes are attached to Package objects.</p>
<p><b>HWLOC_TYPE_DEPTH_MULTIPLE</b> if Normal parents of all memory children do not have the same depth. For instance if some NUMA nodes are attached to Packages while others are attached to Groups.</p> <h3>unsigned hwloc_get_nbobjs_by_depth (<b>hwloc_topology_t</b> topology, int depth)</h3>
<p>Returns the width of level at depth depth.</p>
<p><b>Returns</b></p>
<p>The number of objects at topology depth depth.</p>
<p>0 if there are no objects at depth depth.</p> <h3>int hwloc_get_nbobjs_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type) [inline]</h3>
<p>Returns the width of level type type.</p>
<p><b>Returns</b></p>
<p>The number of objects of type type.</p>
<p>-1 if there are multiple levels with objects of that type, e.g. <b>HWLOC_OBJ_GROUP</b>.</p>

<p>0 if there are no objects at depth depth.</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_by_depth (<b>hwloc_topology_t</b> topology, int depth, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Returns the next object at depth depth.</p>
<p><b>Returns</b></p>
<p>The first object at depth depth if prev is NULL.</p>
<p>The object after prev at depth depth if prev is not NULL.</p>

<p>NULL if there is no such object.</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_obj_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Returns the next object of type type.</p>
<p><b>Returns</b></p>
<p>The first object of type type if prev is NULL.</p>
<p>The object after prev of type type if prev is not NULL.</p>

<p>NULL if there is no such object.</p>

<p>NULL if there are multiple levels with objects of that type (e.g. <b>HWLOC_OBJ_GROUP</b>), the caller may fallback to <b>hwloc_get_obj_by_depth()</b>.</p> <h3><b>hwloc_obj_t</b> hwloc_get_obj_by_depth (<b>hwloc_topology_t</b> topology, int depth, unsigned idx)</h3>
<p>Returns the topology object at logical index idx from depth depth.</p>
<p><b>Returns</b></p>
<p>The object if it exists.</p>
<p>NULL if there is no object with this index and depth.</p> <h3><b>hwloc_obj_t</b> hwloc_get_obj_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, unsigned idx) [inline]</h3>
<p>Returns the topology object at logical index idx with type type.</p>
<p><b>Returns</b></p>
<p>The object if it exists.</p>
<p>NULL if there is no object with this index and type.</p>

<p>NULL if there are multiple levels with objects of that type (e.g. <b>HWLOC_OBJ_GROUP</b>), the caller may fallback to <b>hwloc_get_obj_by_depth()</b>.</p> <h3><b>hwloc_obj_t</b> hwloc_get_root_obj (<b>hwloc_topology_t</b> topology) [inline]</h3>
<p>Returns the top-object of the topology-tree. Its type is <b>HWLOC_OBJ_MACHINE</b>.</p>

<p>This function cannot return NULL.</p> <h3>int hwloc_get_type_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type)</h3>
<p>Returns the depth of objects of type type.</p>
<p><b>Returns</b></p>
<p>The depth of objects of type type.</p>
<p>A negative virtual depth if a NUMA node, I/O or Misc object type is given. These objects are stored in special levels that are not CPU-related. This virtual depth may be passed to other hwloc functions such as <b>hwloc_get_obj_by_depth()</b> but it should not be considered as an actual depth by the application. In particular, it should not be compared with any other object depth or with the entire topology depth.</p>

<p><b>HWLOC_TYPE_DEPTH_UNKNOWN</b> if no object of this type is present on the underlying architecture, or if the OS doesn't provide this kind of information.</p>

<p><b>HWLOC_TYPE_DEPTH_MULTIPLE</b> if type <b>HWLOC_OBJ_GROUP</b> is given and multiple levels of Groups exist.</p> <p><b>Note</b></p>
<p>If the type is absent but a similar type is acceptable, see also <b>hwloc_get_type_or_below_depth()</b> and <b>hwloc_get_type_or_above_depth()</b>.</p>
<p><b>See also</b></p>
<p><b>hwloc_get_memory_parents_depth()</b> for managing the depth of memory objects.</p>
<p><b>hwloc_type_sscanf_as_depth()</b> for returning the depth of objects whose type is given as a string.</p> <h3>int hwloc_get_type_or_above_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type) [inline]</h3>
<p>Returns the depth of objects of type type or above. If no object of this type is present on the underlying architecture, the function returns the depth of the first &quot;present&quot; object typically containing type.</p>

<p>This function is only meaningful for normal object types. If a memory, I/O or Misc object type is given, the corresponding virtual depth is always returned (see <b>hwloc_get_type_depth()</b>).</p>

<p>May return <b>HWLOC_TYPE_DEPTH_MULTIPLE</b> for <b>HWLOC_OBJ_GROUP</b> just like <b>hwloc_get_type_depth()</b>.</p> <h3>int hwloc_get_type_or_below_depth (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type) [inline]</h3>
<p>Returns the depth of objects of type type or below. If no object of this type is present on the underlying architecture, the function returns the depth of the first &quot;present&quot; object typically found inside type.</p>

<p>This function is only meaningful for normal object types. If a memory, I/O or Misc object type is given, the corresponding virtual depth is always returned (see <b>hwloc_get_type_depth()</b>).</p>

<p>May return <b>HWLOC_TYPE_DEPTH_MULTIPLE</b> for <b>HWLOC_OBJ_GROUP</b> just like <b>hwloc_get_type_depth()</b>.</p> <h3>int hwloc_topology_get_depth (<b>hwloc_topology_t</b> restrict topology)</h3>
<p>Get the depth of the hierarchical tree of objects. This is the depth of <b>HWLOC_OBJ_PU</b> objects plus one.</p>

<p><b>Returns</b></p>
<p>the depth of the object tree.</p>
<p><b>Note</b></p>
<p>NUMA nodes, I/O and Misc objects are ignored when computing the depth of the tree (they are placed on special levels).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
