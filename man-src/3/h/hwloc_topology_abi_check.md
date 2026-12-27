---
title: "hwloc_topology_abi_check(3)"
name: "hwloc_topology_abi_check"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_abi_check/"
description: "hwlocality_creation – Topology Creation and Destruction"
---

<p>hwlocality_creation – Topology Creation and Destruction</p> <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct hwloc_topology * hwloc_topology_t</code></pre><h3>Functions</h3><pre><code>int hwloc_topology_init (hwloc_topology_t *topologyp)
int hwloc_topology_load (hwloc_topology_t topology)
void hwloc_topology_destroy (hwloc_topology_t topology)
int hwloc_topology_dup (hwloc_topology_t *newtopology, hwloc_topology_t oldtopology)
int hwloc_topology_abi_check (hwloc_topology_t topology)
void hwloc_topology_check (hwloc_topology_t topology)</code></pre> <h2>Typedef Documentation</h2> <h3>typedef struct hwloc_topology* <b>hwloc_topology_t</b></h3>
<p>Topology context. To be initialized with <b>hwloc_topology_init()</b> and built with <b>hwloc_topology_load()</b>.</p> <h2>Function Documentation</h2> <h3>int hwloc_topology_abi_check (<b>hwloc_topology_t</b> topology)</h3>
<p>Verify that the topology is compatible with the current hwloc library. This is useful when using the same topology structure (in memory) in different libraries that may use different hwloc installations (for instance if one library embeds a specific version of hwloc, while another library uses a default system-wide hwloc installation).</p>

<p>If all libraries/programs use the same hwloc installation, this function always returns success.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if incompatible.</p> <p><b>Note</b></p>
<p>If sharing between processes with <b>hwloc_shmem_topology_write()</b>, the relevant check is already performed inside <b>hwloc_shmem_topology_adopt()</b>.</p> <h3>void hwloc_topology_check (<b>hwloc_topology_t</b> topology)</h3>
<p>Run internal checks on a topology structure. The program aborts if an inconsistency is detected in the given topology.</p>

<p><b>Parameters</b></p>
<p><i>topology</i> is the topology to be checked</p>
<p><b>Note</b></p>
<p>This routine is only useful to developers.</p>
<p>The input topology should have been previously loaded with <b>hwloc_topology_load()</b>.</p> <h3>void hwloc_topology_destroy (<b>hwloc_topology_t</b> topology)</h3>
<p>Terminate and free a topology context.</p>
<p><b>Parameters</b></p>
<p><i>topology</i> is the topology to be freed</p> <h3>int hwloc_topology_dup (<b>hwloc_topology_t</b> * newtopology, <b>hwloc_topology_t</b> oldtopology)</h3>
<p>Duplicate a topology. The entire topology structure as well as its objects are duplicated into a new one.</p>

<p>This is useful for keeping a backup while modifying a topology.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>Object userdata is not duplicated since hwloc does not know what it point to. The objects of both old and new topologies will point to the same userdata.</p> <h3>int hwloc_topology_init (<b>hwloc_topology_t</b> * topologyp)</h3>
<p>Allocate a topology context.</p>
<p><b>Parameters</b></p>
<p><i>topologyp</i> is assigned a pointer to the new allocated context.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p> <h3>int hwloc_topology_load (<b>hwloc_topology_t</b> topology)</h3>
<p>Build the actual topology. Build the actual topology once initialized with <b>hwloc_topology_init()</b> and tuned with <b>Topology Detection Configuration and Query</b> and <b>Changing the Source of Topology Discovery</b> routines. No other routine may be called earlier using this topology context.</p>

<p><b>Parameters</b></p>
<p><i>topology</i> is the topology to be loaded with objects.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>On failure, the topology is reinitialized. It should be either destroyed with <b>hwloc_topology_destroy()</b> or configured and loaded again.</p>
<p>This function may be called only once per topology.</p>

<p>The binding of the current thread or process may temporarily change during this call but it will be restored before it returns.</p> <p><b>See also</b></p>
<p><b>Topology Detection Configuration and Query</b> and <b>Changing the Source of Topology Discovery</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
