---

title: "hwlocality_object_sets(3)"
name: "hwlocality_object_sets"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwlocality_object_sets/"
description: "hwlocality_object_sets – Object Sets (hwloc_cpuset_t and hwloc_nodeset_t)"
---

<p>hwlocality_object_sets – Object Sets (hwloc_cpuset_t and hwloc_nodeset_t)</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef hwloc_bitmap_t hwloc_cpuset_t
typedef hwloc_const_bitmap_t hwloc_const_cpuset_t
typedef hwloc_bitmap_t hwloc_nodeset_t
typedef hwloc_const_bitmap_t hwloc_const_nodeset_t</code></pre><h2>Detailed Description</h2>
<p>Hwloc uses bitmaps to represent two distinct kinds of object sets: CPU sets (<b>hwloc_cpuset_t</b>) and NUMA node sets (<b>hwloc_nodeset_t</b>). These types are both typedefs to a common back end type (<b>hwloc_bitmap_t</b>), and therefore all the hwloc bitmap functions are applicable to both <b>hwloc_cpuset_t</b> and <b>hwloc_nodeset_t</b> (see <b>The bitmap API</b>).</p>

<p>The rationale for having two different types is that even though the actions one wants to perform on these types are the same (e.g., enable and disable individual items in the set/mask), they're used in very different contexts: one for specifying which processors to use and one for specifying which NUMA nodes to use. Hence, the name difference is really just to reflect the intent of where the type is used.</p> <h2>Typedef Documentation</h2> <h3>typedef <b>hwloc_const_bitmap_t</b> <b>hwloc_const_cpuset_t</b></h3>
<p>A non-modifiable <b>hwloc_cpuset_t</b>.</p> <h3>typedef <b>hwloc_const_bitmap_t</b> <b>hwloc_const_nodeset_t</b></h3>
<p>A non-modifiable <b>hwloc_nodeset_t</b>.</p> <h3>typedef <b>hwloc_bitmap_t</b> <b>hwloc_cpuset_t</b></h3>
<p>A CPU set is a bitmap whose bits are set according to CPU physical OS indexes. It may be consulted and modified with the bitmap API as any <b>hwloc_bitmap_t</b> (see <b>hwloc/bitmap.h</b>).</p>

<p>Each bit may be converted into a PU object using <b>hwloc_get_pu_obj_by_os_index()</b>.</p>
<p><b>See also</b></p>
<p>faq_indexes</p> <h3>typedef <b>hwloc_bitmap_t</b> <b>hwloc_nodeset_t</b></h3>
<p>A node set is a bitmap whose bits are set according to NUMA memory node physical OS indexes. It may be consulted and modified with the bitmap API as any <b>hwloc_bitmap_t</b> (see <b>hwloc/bitmap.h</b>). Each bit may be converted into a NUMA node object using <b>hwloc_get_numanode_obj_by_os_index()</b>.</p>
<p><b>See also</b></p>
<p>faq_indexes</p>
<p>When binding memory on a system without any NUMA node, the single main memory bank is considered as NUMA node #0.</p>

<p>See also <b>Converting between CPU sets and node sets</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
