---
title: "HWLOC_DISTANCES_ADD_FLAG_GROUP_INACCURATE(3)"
name: "hwloc_distances_add_flag_group_inaccurate"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_distances_add_flag_group_inaccurate/"
description: "hwlocality_distances_add – Add distances between objects"
---

<p>hwlocality_distances_add – Add distances between objects</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef void * hwloc_distances_add_handle_t</code></pre><h3>Enumerations</h3><p>enum hwloc_distances_add_flag_e { HWLOC_DISTANCES_ADD_FLAG_GROUP, HWLOC_DISTANCES_ADD_FLAG_GROUP_INACCURATE }</p><h3>Functions</h3><pre><code>hwloc_distances_add_handle_t hwloc_distances_add_create (hwloc_topology_t topology, const char *name, unsigned long kind, unsigned long flags)
int hwloc_distances_add_values (hwloc_topology_t topology, hwloc_distances_add_handle_t handle, unsigned nbobjs, hwloc_obj_t *objs, hwloc_uint64_t *values, unsigned long flags)
int hwloc_distances_add_commit (hwloc_topology_t topology, hwloc_distances_add_handle_t handle, unsigned long flags)</code></pre><h2>Detailed Description</h2>
<p>The usual way to add distances is:</p>

<pre>hwloc_distances_add_handle_t handle;
int err = -1;
handle = hwloc_distances_add_create(topology, &quot;name&quot;, kind, 0);
if (handle) {
  err = hwloc_distances_add_values(topology, handle, nbobjs, objs, values, 0);
  if (!err)
    err = hwloc_distances_add_commit(topology, handle, flags);
}
</pre>
<p> <br/> If err is 0 at the end, then addition was successful.</p> <h2>Typedef Documentation</h2> <h3>typedef void* <b>hwloc_distances_add_handle_t</b></h3>
<p>Handle to a new distances structure during its addition to the topology.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_distances_add_flag_e</b></h3>
<p>Flags for adding a new distances to a topology.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_DISTANCES_ADD_FLAG_GROUP </i></b></dt> 
<dd>Try to group objects based on the newly provided distance information. Grouping is only performed when the distances structure contains latencies, and when all objects are of the same type.</dd> 
<dt><b><i>HWLOC_DISTANCES_ADD_FLAG_GROUP_INACCURATE </i></b></dt> 
<dd>If grouping, consider the distance values as inaccurate and relax the comparisons during the grouping algorithms. The actual accuracy may be modified through the HWLOC_GROUPING_ACCURACY environment variable (see <b>Environment variables for tweaking hwloc heuristics</b>).</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_distances_add_commit (<b>hwloc_topology_t</b> topology, <b>hwloc_distances_add_handle_t</b> handle, unsigned long flags)</h3>
<p>Commit a new distances structure. This function finalizes the distances structure and inserts in it the topology.</p>

<p>Parameter handle was previously returned by <b>hwloc_distances_add_create()</b>. Then objects and values were specified with <b>hwloc_distances_add_values()</b>.</p>

<p>flags configures the behavior of the function using an optional OR'ed set of <b>hwloc_distances_add_flag_e</b>. It may be used to request the grouping of existing objects based on distances.</p>

<p>On error, the temporary distances structure and its content are destroyed.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error.</p> <h3><b>hwloc_distances_add_handle_t</b> hwloc_distances_add_create (<b>hwloc_topology_t</b> topology, const char * name, unsigned long kind, unsigned long flags)</h3>
<p>Create a new empty distances structure. Create an empty distances structure to be filled with <b>hwloc_distances_add_values()</b> and then committed with <b>hwloc_distances_add_commit()</b>.</p>

<p>Parameter name is optional, it may be NULL. Otherwise, it will be copied internally and may later be freed by the caller.</p>

<p>kind specifies the kind of distance as a OR'ed set of <b>hwloc_distances_kind_e</b>. Only one kind of meaning and one kind of provenance may be given if appropriate (e.g. <b>HWLOC_DISTANCES_KIND_MEANS_BANDWIDTH</b> and <b>HWLOC_DISTANCES_KIND_FROM_USER</b>). Kind <b>HWLOC_DISTANCES_KIND_HETEROGENEOUS_TYPES</b> will be automatically set according to objects having different types in <b>hwloc_distances_add_values()</b>.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>A <b>hwloc_distances_add_handle_t</b> that should then be passed to <b>hwloc_distances_add_values()</b> and <b>hwloc_distances_add_commit()</b>.</p>
<p>NULL on error.</p> <h3>int hwloc_distances_add_values (<b>hwloc_topology_t</b> topology, <b>hwloc_distances_add_handle_t</b> handle, unsigned nbobjs, <b>hwloc_obj_t</b> * objs, hwloc_uint64_t * values, unsigned long flags)</h3>
<p>Specify the objects and values in a new empty distances structure. Specify the objects and values for a new distances structure that was returned as a handle by <b>hwloc_distances_add_create()</b>. The structure must then be committed with <b>hwloc_distances_add_commit()</b>.</p>

<p>The number of objects is nbobjs and the array of objects is objs. Distance values are stored as a one-dimension array in values. The distance from object i to object j is in slot i*nbobjs+j.</p>

<p>nbobjs must be at least 2.</p>

<p>Arrays objs and values will be copied internally, they may later be freed by the caller.</p>

<p>On error, the temporary distances structure and its content are destroyed.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
