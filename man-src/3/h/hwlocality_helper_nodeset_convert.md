---

title: "hwlocality_helper_nodeset_convert(3)"
name: "hwlocality_helper_nodeset_convert"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwlocality_helper_nodeset_convert/"
description: "hwlocality_helper_nodeset_convert – Converting between CPU sets and node sets"
---

<p>hwlocality_helper_nodeset_convert – Converting between CPU sets and node sets</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_cpuset_to_nodeset (hwloc_topology_t topology, hwloc_const_cpuset_t _cpuset, hwloc_nodeset_t nodeset)
int hwloc_cpuset_from_nodeset (hwloc_topology_t topology, hwloc_cpuset_t _cpuset, hwloc_const_nodeset_t nodeset)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_cpuset_from_nodeset (<b>hwloc_topology_t</b> topology, <b>hwloc_cpuset_t</b> _cpuset, <b>hwloc_const_nodeset_t</b> nodeset) [inline]</h3>
<p>Convert a NUMA node set into a CPU set. For each NUMA node included in the input nodeset, set the corresponding local PUs in the output _cpuset.</p>

<p>If some CPUs have no local NUMA nodes, this function never sets their indexes in the output CPU set, even if a full node set is given in input.</p>

<p>Hence the entire topology node set is converted into the set of all CPUs that have some local NUMA nodes.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM on internal reallocation failure.</p> <h3>int hwloc_cpuset_to_nodeset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> _cpuset, <b>hwloc_nodeset_t</b> nodeset) [inline]</h3>
<p>Convert a CPU set into a NUMA node set. For each PU included in the input _cpuset, set the corresponding local NUMA node(s) in the output nodeset.</p>

<p>If some NUMA nodes have no CPUs at all, this function never sets their indexes in the output node set, even if a full CPU set is given in input.</p>

<p>Hence the entire topology CPU set is converted into the set of all nodes that have some local CPUs.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM on internal reallocation failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
