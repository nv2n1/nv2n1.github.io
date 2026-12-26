---

title: "hwloc_topology_export_synthetic(3)"
name: "hwloc_topology_export_synthetic"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_export_synthetic/"
description: "hwlocality_syntheticexport – Exporting Topologies to Synthetic"
---

<p>hwlocality_syntheticexport – Exporting Topologies to Synthetic</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_topology_export_synthetic_flags_e { HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_NO_EXTENDED_TYPES, HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_NO_ATTRS, HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_V1, HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_IGNORE_MEMORY }</p><h3>Functions</h3><pre><code>int hwloc_topology_export_synthetic (hwloc_topology_t topology, char *buffer, size_t buflen, unsigned long flags)</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_topology_export_synthetic_flags_e</b></h3>
<p>Flags for exporting synthetic topologies. Flags to be given as a OR'ed set to <b>hwloc_topology_export_synthetic()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_NO_EXTENDED_TYPES </i></b></dt> 
<dd>Export extended types such as L2dcache as basic types such as Cache. This is required if loading the synthetic description with hwloc &lt; 1.9.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_NO_ATTRS </i></b></dt> 
<dd>Do not export level attributes. Ignore level attributes such as memory/cache sizes or PU indexes. This is required if loading the synthetic description with hwloc &lt; 1.10.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_V1 </i></b></dt> 
<dd>Export the memory hierarchy as expected in hwloc 1.x. Instead of attaching memory children to levels, export single NUMA node child as normal intermediate levels, when possible. This is required if loading the synthetic description with hwloc 1.x. However this may fail if some objects have multiple local NUMA nodes.</dd> 
<dt><b><i>HWLOC_TOPOLOGY_EXPORT_SYNTHETIC_FLAG_IGNORE_MEMORY </i></b></dt> 
<dd>Do not export memory information. Only export the actual hierarchy of normal CPU-side objects and ignore where memory is attached. This is useful for when the hierarchy of CPUs is what really matters, but it behaves as if there was a single machine-wide NUMA node.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_topology_export_synthetic (<b>hwloc_topology_t</b> topology, char * buffer, size_t buflen, unsigned long flags)</h3>
<p>Export the topology as a synthetic string. At most buflen characters will be written in buffer, including the terminating \0.</p>

<p>This exported string may be given back to <b>hwloc_topology_set_synthetic()</b>.</p>

<p>flags is a OR'ed set of <b>hwloc_topology_export_synthetic_flags_e</b>.</p>

<p><b>Returns</b></p>
<p>The number of characters that were written, not including the terminating \0.</p>
<p>-1 if the topology could not be exported, for instance if it is not symmetric.</p> <p><b>Note</b></p>
<p>I/O and Misc children are ignored, the synthetic string only describes normal children.</p>
<p>A 1024-byte buffer should be large enough for exporting topologies in the vast majority of cases.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
