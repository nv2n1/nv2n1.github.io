---
title: "HWLOC_ALLOW_FLAG_LOCAL_RESTRICTIONS(3)"
name: "hwloc_allow_flag_local_restrictions"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_allow_flag_local_restrictions/"
description: "hwlocality_tinker – Modifying a loaded Topology"
---

<p>hwlocality_tinker – Modifying a loaded Topology</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_restrict_flags_e { HWLOC_RESTRICT_FLAG_REMOVE_CPULESS, HWLOC_RESTRICT_FLAG_BYNODESET = (1UL&lt;&lt;3), HWLOC_RESTRICT_FLAG_REMOVE_MEMLESS, HWLOC_RESTRICT_FLAG_ADAPT_MISC, HWLOC_RESTRICT_FLAG_ADAPT_IO } enum hwloc_allow_flags_e { HWLOC_ALLOW_FLAG_ALL, HWLOC_ALLOW_FLAG_LOCAL_RESTRICTIONS, HWLOC_ALLOW_FLAG_CUSTOM }</p><h3>Functions</h3><pre><code>int hwloc_topology_restrict (hwloc_topology_t restrict topology, hwloc_const_bitmap_t set, unsigned long flags)
int hwloc_topology_allow (hwloc_topology_t restrict topology, hwloc_const_cpuset_t cpuset, hwloc_const_nodeset_t nodeset, unsigned long flags)
hwloc_obj_t hwloc_topology_insert_misc_object (hwloc_topology_t topology, hwloc_obj_t parent, const char *name)
hwloc_obj_t hwloc_topology_alloc_group_object (hwloc_topology_t topology)
int hwloc_topology_free_group_object (hwloc_topology_t topology, hwloc_obj_t group)
hwloc_obj_t hwloc_topology_insert_group_object (hwloc_topology_t topology, hwloc_obj_t group)
int hwloc_obj_add_other_obj_sets (hwloc_obj_t dst, hwloc_obj_t src)
int hwloc_topology_refresh (hwloc_topology_t topology)</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_allow_flags_e</b></h3>
<p>Flags to be given to <b>hwloc_topology_allow()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_ALLOW_FLAG_ALL </i></b></dt> 
<dd>Mark all objects as allowed in the topology. cpuset and nođeset given to <b>hwloc_topology_allow()</b> must be NULL.</dd> 
<dt><b><i>HWLOC_ALLOW_FLAG_LOCAL_RESTRICTIONS </i></b></dt> 
<dd>Only allow objects that are available to the current process. The topology must have <b>HWLOC_TOPOLOGY_FLAG_IS_THISSYSTEM</b> so that the set of available resources can actually be retrieved from the operating system.  </dd>
</dl>
<p>cpuset and nođeset given to <b>hwloc_topology_allow()</b> must be NULL.</p>
<dl> 
<dt><b><i>HWLOC_ALLOW_FLAG_CUSTOM </i></b></dt> 
<dd>Allow a custom set of objects, given to <b>hwloc_topology_allow()</b> as cpuset and/or nodeset parameters.</dd>
</dl> <h3>enum <b>hwloc_restrict_flags_e</b></h3>
<p>Flags to be given to <b>hwloc_topology_restrict()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_RESTRICT_FLAG_REMOVE_CPULESS </i></b></dt> 
<dd>Remove all objects that became CPU-less. By default, only objects that contain no PU and no memory are removed. This flag may not be used with <b>HWLOC_RESTRICT_FLAG_BYNODESET</b>.</dd> 
<dt><b><i>HWLOC_RESTRICT_FLAG_BYNODESET </i></b></dt> 
<dd>Restrict by nodeset instead of CPU set. Only keep objects whose nodeset is included or partially included in the given set. This flag may not be used with <b>HWLOC_RESTRICT_FLAG_REMOVE_CPULESS</b>.</dd> 
<dt><b><i>HWLOC_RESTRICT_FLAG_REMOVE_MEMLESS </i></b></dt> 
<dd>Remove all objects that became Memory-less. By default, only objects that contain no PU and no memory are removed. This flag may only be used with <b>HWLOC_RESTRICT_FLAG_BYNODESET</b>.</dd> 
<dt><b><i>HWLOC_RESTRICT_FLAG_ADAPT_MISC </i></b></dt> 
<dd>Move Misc objects to ancestors if their parents are removed during restriction. If this flag is not set, Misc objects are removed when their parents are removed.</dd> 
<dt><b><i>HWLOC_RESTRICT_FLAG_ADAPT_IO </i></b></dt> 
<dd>Move I/O objects to ancestors if their parents are removed during restriction. If this flag is not set, I/O devices and bridges are removed when their parents are removed.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_obj_add_other_obj_sets (<b>hwloc_obj_t</b> dst, <b>hwloc_obj_t</b> src)</h3>
<p>Setup object cpusets/nodesets by OR'ing another object's sets. For each defined cpuset or nodeset in src, allocate the corresponding set in dst and add src to it by OR'ing sets.</p>

<p>This function is convenient between <b>hwloc_topology_alloc_group_object()</b> and <b>hwloc_topology_insert_group_object()</b>. It builds the sets of the new Group that will be inserted as a new intermediate parent of several objects.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM if some internal reallocation failed.</p> <h3><b>hwloc_obj_t</b> hwloc_topology_alloc_group_object (<b>hwloc_topology_t</b> topology)</h3>
<p>Allocate a Group object to insert later with <b>hwloc_topology_insert_group_object()</b>. This function returns a new Group object.</p>

<p>The caller should (at least) initialize its sets before inserting the object in the topology, see <b>hwloc_topology_insert_group_object()</b>. Or it may decide not to insert and just free the group object by calling <b>hwloc_topology_free_group_object()</b>.</p>

<p><b>Returns</b></p>
<p>The allocated object on success.</p>
<p>NULL on error.</p> <p><b>Note</b></p>
<p>If successfully inserted by <b>hwloc_topology_insert_group_object()</b>, the object will be freed when the entire topology is freed. If insertion failed (e.g. NULL or empty CPU and node-sets), it is freed before returning the error.</p> <h3>int hwloc_topology_allow (<b>hwloc_topology_t</b> restrict topology, <b>hwloc_const_cpuset_t</b> cpuset, <b>hwloc_const_nodeset_t</b> nodeset, unsigned long flags)</h3>
<p>Change the sets of allowed PUs and NUMA nodes in the topology. This function only works if the <b>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED</b> was set on the topology. It does not modify any object, it only changes the sets returned by <b>hwloc_topology_get_allowed_cpuset()</b> and <b>hwloc_topology_get_allowed_nodeset()</b>.</p>

<p>It is notably useful when importing a topology from another process running in a different Linux Cgroup.</p>

<p>flags must be set to one flag among <b>hwloc_allow_flags_e</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>Removing objects from a topology should rather be performed with <b>hwloc_topology_restrict()</b>.</p> <h3>int hwloc_topology_free_group_object (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> group)</h3>
<p>Free a group object allocated with <b>hwloc_topology_alloc_group_object()</b>. This function is only useful if the group object was not given to <b>hwloc_topology_insert_group_object()</b> as planned.</p>

<p><b>Note</b></p>
<p>topology must be the same as the one previously passed to <b>hwloc_topology_alloc_group_object()</b>.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if an invalid topology is given.</p> <h3><b>hwloc_obj_t</b> hwloc_topology_insert_group_object (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> group)</h3>
<p>Add more structure to the topology by adding an intermediate Group. The caller should first allocate a new Group object with <b>hwloc_topology_alloc_group_object()</b>. Then it must setup at least one of its CPU or node sets to specify the final location of the Group in the topology. Then the object can be passed to this function for actual insertion in the topology.</p>

<p>The main use case for this function is to group a subset of siblings among the list of children below a single parent. For instance, if grouping 4 cores out of a 8-core socket, the logical list of cores will be reordered so that the 4 grouped ones are consecutive. Then, if needed, a new depth is added between the parent and those children, and the Group is inserted there. At the end, the 4 grouped cores are now children of the Group, which replaces them as a child of the original parent.</p>

<p>In practice, the grouped objects are specified through cpusets and/or nodesets, for instance using <b>hwloc_obj_add_other_obj_sets()</b> iteratively. Hence it is possible to group objects that are not children of the same parent, for instance some PUs below the 4 cores in example above. However this general case may fail if the expected Group conflicts with the existing hierarchy. For instance if each core has two PUs, it is not possible to insert a Group containing a single PU of each core.</p>

<p>To specify the objects to group, either the cpuset or nodeset field (or both, if compatible) must be set to a non-empty bitmap. The complete_cpuset or complete_nodeset may be set instead if inserting with respect to the complete topology (including disallowed, offline or unknown objects). These sets cannot be larger than the current topology, or they would get restricted silently. The core will setup the other sets after actual insertion.</p>

<p>The subtype object attribute may be defined with <b>hwloc_obj_set_subtype()</b> to display something else than &quot;Group&quot; as the type name for this object in lstopo. Custom name-value info pairs may be added with <b>hwloc_obj_add_info()</b> after insertion.</p>

<p>The group dont_merge attribute may be set to 1 to prevent the hwloc core from ever merging this object with another hierarchically-identical object. This is useful when the Group itself describes an important feature that cannot be exposed anywhere else in the hierarchy.</p>

<p>The group kind attribute may be set to a high value such as 0xffffffff to tell hwloc that this new Group should always be discarded in favor of any existing Group with the same locality.</p>

<p><b>Note</b></p>
<p>Inserting a group adds some locality information to the topology, hence the existing objects may get reordered (including PUs and NUMA nodes), and their logical indexes may change.</p>
<p>If the insertion fails, the input group object is freed.</p>

<p>If the group object should be discarded instead of inserted, it may be passed to <b>hwloc_topology_free_group_object()</b> instead.</p>

<p>topology must be the same as the one previously passed to <b>hwloc_topology_alloc_group_object()</b>.</p> <p><b>Returns</b></p>
<p>The inserted object if it was properly inserted.</p>
<p>An existing object if the Group was merged or discarded because the topology already contained an object at the same location (the Group did not add any hierarchy information).</p>

<p>NULL if the insertion failed because of conflicting sets in topology tree.</p>

<p>NULL if Group objects are filtered-out of the topology (<b>HWLOC_TYPE_FILTER_KEEP_NONE</b>).</p>

<p>NULL if the object was discarded because no set was initialized in the Group before insert, or all of them were empty.</p> <h3><b>hwloc_obj_t</b> hwloc_topology_insert_misc_object (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> parent, const char * name)</h3>
<p>Add a MISC object as a leaf of the topology. A new MISC object will be created and inserted into the topology at the position given by parent. It is appended to the list of existing Misc children, without ever adding any intermediate hierarchy level. This is useful for annotating the topology without actually changing the hierarchy.</p>

<p>name is supposed to be unique across all Misc objects in the topology. It will be duplicated to setup the new object attributes.</p>

<p>The new leaf object will not have any cpuset.</p>

<p>The subtype object attribute may be defined with <b>hwloc_obj_set_subtype()</b> after successful insertion.</p>

<p><b>Returns</b></p>
<p>the newly-created object</p>
<p>NULL on error.</p>

<p>NULL if Misc objects are filtered-out of the topology (<b>HWLOC_TYPE_FILTER_KEEP_NONE</b>).</p> <p><b>Note</b></p>
<p>If name contains some non-printable characters, they will be dropped when exporting to XML, see <b>hwloc_topology_export_xml()</b> in <b>hwloc/export.h</b>.</p> <h3>int hwloc_topology_refresh (<b>hwloc_topology_t</b> topology)</h3>
<p>Refresh internal structures after topology modification. Modifying the topology (by restricting, adding objects, modifying structures such as distances or memory attributes, etc.) may cause some internal caches to become invalid. These caches are automatically refreshed when accessed but this refreshing is not thread-safe.</p>

<p>This function is not thread-safe either, but it is a good way to end a non-thread-safe phase of topology modification. Once this refresh is done, multiple threads may concurrently consult the topology, objects, distances, attributes, etc.</p>

<p>See also <b>Thread Safety</b></p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if some internal reallocation failed.</p> <h3>int hwloc_topology_restrict (<b>hwloc_topology_t</b> restrict topology, <b>hwloc_const_bitmap_t</b> set, unsigned long flags)</h3>
<p>Restrict the topology to the given CPU set or nodeset. Topology topology is modified so as to remove all objects that are not included (or partially included) in the CPU set set. All objects CPU and node sets are restricted accordingly.</p>

<p>By default, set is a CPU set. It means that the set of PUs in the topology is restricted. Once some PUs got removed, their parents may also get removed recursively if they became child-less.</p>

<p>If <b>HWLOC_RESTRICT_FLAG_BYNODESET</b> is passed in flags, set is considered a nodeset instead of a CPU set. It means that the set of NUMA nodes in the topology is restricted (instead of PUs). Once some NUMA nodes got removed, their parents may also get removed recursively if they became child-less.</p>

<p>flags is a OR'ed set of <b>hwloc_restrict_flags_e</b>.</p>

<p><b>Note</b></p>
<p>Restricting the topology removes some locality information, hence the remaining objects may get reordered (including PUs and NUMA nodes), and their logical indexes may change.</p>
<p>This call may not be reverted by restricting back to a larger set. Once dropped during restriction, objects may not be brought back, except by loading another topology with <b>hwloc_topology_load()</b>.</p> <p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if the input set is invalid. The topology is not modified in this case.</p>

<p>-1 with errno set to ENOMEM on failure to allocate internal data. The topology is reinitialized in this case. It should be either destroyed with <b>hwloc_topology_destroy()</b> or configured and loaded again.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
