---

title: "hwloc_get_ancestor_obj_by_depth(3)"
name: "hwloc_get_ancestor_obj_by_depth"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_ancestor_obj_by_depth/"
description: "hwlocality_helper_ancestors – Looking at Ancestor and Child Objects"
---

<p>hwlocality_helper_ancestors – Looking at Ancestor and Child Objects</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_obj_t hwloc_get_ancestor_obj_by_depth (hwloc_topology_t topology, int depth, hwloc_obj_t obj)
hwloc_obj_t hwloc_get_ancestor_obj_by_type (hwloc_topology_t topology, hwloc_obj_type_t type, hwloc_obj_t obj)
hwloc_obj_t hwloc_get_common_ancestor_obj (hwloc_topology_t topology, hwloc_obj_t obj1, hwloc_obj_t obj2)
int hwloc_obj_is_in_subtree (hwloc_topology_t topology, hwloc_obj_t obj, hwloc_obj_t subtree_root)
hwloc_obj_t hwloc_get_next_child (hwloc_topology_t topology, hwloc_obj_t parent, hwloc_obj_t prev)</code></pre><h2>Detailed Description</h2>
<p>Be sure to see the figure in <b>Terms and Definitions</b> that shows a complete topology tree, including depths, child/sibling/cousin relationships, and an example of an asymmetric topology where one package has fewer caches than its peers.</p> <h2>Function Documentation</h2> <h3><b>hwloc_obj_t</b> hwloc_get_ancestor_obj_by_depth (<b>hwloc_topology_t</b> topology, int depth, <b>hwloc_obj_t</b> obj) [inline]</h3>
<p>Returns the ancestor object of obj at depth depth.</p>
<p><b>Returns</b></p>
<p>the ancestor if any.</p>
<p>NULL if no such ancestor exists.</p> <p><b>Note</b></p>
<p>depth should not be the depth of PU or NUMA objects since they are ancestors of no objects (except Misc or I/O). This function rather expects an intermediate level depth, such as the depth of Packages, Cores, or Caches.</p> <h3><b>hwloc_obj_t</b> hwloc_get_ancestor_obj_by_type (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_type_t</b> type, <b>hwloc_obj_t</b> obj) [inline]</h3>
<p>Returns the ancestor object of obj with type type.</p>
<p><b>Returns</b></p>
<p>the ancestor if any.</p>
<p>NULL if no such ancestor exists.</p> <p><b>Note</b></p>
<p>if multiple matching ancestors exist (e.g. multiple levels of <b>HWLOC_OBJ_GROUP</b>) the lowest one is returned.</p>
<p>type should not be <b>HWLOC_OBJ_PU</b> or <b>HWLOC_OBJ_NUMANODE</b> since these objects are ancestors of no objects (except Misc or I/O). This function rather expects an intermediate object type, such as <b>HWLOC_OBJ_PACKAGE</b>, <b>HWLOC_OBJ_CORE</b>, etc.</p> <h3><b>hwloc_obj_t</b> hwloc_get_common_ancestor_obj (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj1, <b>hwloc_obj_t</b> obj2) [inline]</h3>
<p>Returns the common parent object to objects obj1 and obj2.</p>
<p><b>Returns</b></p>
<p>the common ancestor.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_child (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> parent, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Return the next child. Return the next child among the normal children list, then among the memory children list, then among the I/O children list, then among the Misc children list.</p>

<p><b>Returns</b></p>
<p>the first child if prev is NULL.</p>
<p>the next child if prev is not NULL.</p>

<p>NULL when there is no next child.</p> <h3>int hwloc_obj_is_in_subtree (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> obj, <b>hwloc_obj_t</b> subtree_root) [inline]</h3>
<p>Returns true if obj is inside the subtree beginning with ancestor object subtree_root.</p>
<p><b>Returns</b></p>
<p>1 is the object is in the subtree, 0 otherwise.</p>
<p><b>Note</b></p>
<p>This function cannot work if obj and subtree_root objects do not have CPU sets (I/O or Misc objects).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
