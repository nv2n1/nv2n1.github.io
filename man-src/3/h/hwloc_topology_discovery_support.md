---

title: "hwloc_topology_discovery_support(3)"
name: "hwloc_topology_discovery_support"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_discovery_support/"
description: "hwloc_topology_discovery_support"
---

<p>hwloc_topology_discovery_support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned char pu unsigned char numa unsigned char numa_memory unsigned char disallowed_pu unsigned char disallowed_numa unsigned char cpukind_efficiency</p><h2>Detailed Description</h2>
<p>Flags describing actual discovery support for this topology.</p> <h2>Field Documentation</h2> <h3>unsigned char hwloc_topology_discovery_support::cpukind_efficiency</h3>
<p>Detecting the efficiency of CPU kinds is supported, see <b>Kinds of CPU cores</b>.</p> <h3>unsigned char hwloc_topology_discovery_support::disallowed_numa</h3>
<p>Detecting and identifying NUMA nodes that are not available to the current process is supported.</p> <h3>unsigned char hwloc_topology_discovery_support::disallowed_pu</h3>
<p>Detecting and identifying PU objects that are not available to the current process is supported.</p> <h3>unsigned char hwloc_topology_discovery_support::numa</h3>
<p>Detecting the number of NUMA nodes is supported.</p> <h3>unsigned char hwloc_topology_discovery_support::numa_memory</h3>
<p>Detecting the amount of memory in NUMA nodes is supported.</p> <h3>unsigned char hwloc_topology_discovery_support::pu</h3>
<p>Detecting the number of PU objects is supported.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
