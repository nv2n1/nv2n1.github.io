---

title: "hwloc_topology_get_complete_nodeset(3)"
name: "hwloc_topology_get_complete_nodeset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_get_complete_nodeset/"
description: "hwlocality_helper_topology_sets – CPU and node sets of entire topologies"
---

<p>hwlocality_helper_topology_sets – CPU and node sets of entire topologies</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_const_cpuset_t hwloc_topology_get_complete_cpuset (hwloc_topology_t topology)
hwloc_const_cpuset_t hwloc_topology_get_topology_cpuset (hwloc_topology_t topology)
hwloc_const_cpuset_t hwloc_topology_get_allowed_cpuset (hwloc_topology_t topology)
hwloc_const_nodeset_t hwloc_topology_get_complete_nodeset (hwloc_topology_t topology)
hwloc_const_nodeset_t hwloc_topology_get_topology_nodeset (hwloc_topology_t topology)
hwloc_const_nodeset_t hwloc_topology_get_allowed_nodeset (hwloc_topology_t topology)</code></pre> <h2>Function Documentation</h2> <h3><b>hwloc_const_cpuset_t</b> hwloc_topology_get_allowed_cpuset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get allowed CPU set.</p>
<p><b>Returns</b></p>
<p>the CPU set of allowed processors of the system.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>If the topology flag <b>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED</b> was not set, this is identical to <b>hwloc_topology_get_topology_cpuset()</b>, which means all PUs are allowed.</p>

<p>If <b>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED</b> was set, applying <b>hwloc_bitmap_intersects()</b> on the result of this function and on an object cpuset checks whether there are allowed PUs inside that object. Applying <b>hwloc_bitmap_and()</b> returns the list of these allowed PUs.</p>

<p>The returned cpuset is not newly allocated and should thus not be changed or freed, <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p> <h3><b>hwloc_const_nodeset_t</b> hwloc_topology_get_allowed_nodeset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get allowed node set.</p>
<p><b>Returns</b></p>
<p>the node set of allowed memory of the system.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>If the topology flag <b>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED</b> was not set, this is identical to <b>hwloc_topology_get_topology_nodeset()</b>, which means all NUMA nodes are allowed.</p>

<p>If <b>HWLOC_TOPOLOGY_FLAG_INCLUDE_DISALLOWED</b> was set, applying <b>hwloc_bitmap_intersects()</b> on the result of this function and on an object nodeset checks whether there are allowed NUMA nodes inside that object. Applying <b>hwloc_bitmap_and()</b> returns the list of these allowed NUMA nodes.</p>

<p>The returned nodeset is not newly allocated and should thus not be changed or freed, <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p> <h3><b>hwloc_const_cpuset_t</b> hwloc_topology_get_complete_cpuset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get complete CPU set.</p>
<p><b>Returns</b></p>
<p>the complete CPU set of processors of the system.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>The returned cpuset is not newly allocated and should thus not be changed or freed; <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p>

<p>This is equivalent to retrieving the root object complete CPU-set.</p> <h3><b>hwloc_const_nodeset_t</b> hwloc_topology_get_complete_nodeset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get complete node set.</p>
<p><b>Returns</b></p>
<p>the complete node set of memory of the system.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>The returned nodeset is not newly allocated and should thus not be changed or freed; <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p>

<p>This is equivalent to retrieving the root object complete nodeset.</p> <h3><b>hwloc_const_cpuset_t</b> hwloc_topology_get_topology_cpuset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get topology CPU set.</p>
<p><b>Returns</b></p>
<p>the CPU set of processors of the system for which hwloc provides topology information. This is equivalent to the cpuset of the system object.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>The returned cpuset is not newly allocated and should thus not be changed or freed; <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p>

<p>This is equivalent to retrieving the root object CPU-set.</p> <h3><b>hwloc_const_nodeset_t</b> hwloc_topology_get_topology_nodeset (<b>hwloc_topology_t</b> topology)</h3>
<p>Get topology node set.</p>
<p><b>Returns</b></p>
<p>the node set of memory of the system for which hwloc provides topology information. This is equivalent to the nodeset of the system object.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>The returned nodeset is not newly allocated and should thus not be changed or freed; <b>hwloc_bitmap_dup()</b> must be used to obtain a local copy.</p>

<p>This is equivalent to retrieving the root object nodeset.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
