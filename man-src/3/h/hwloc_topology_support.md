---

title: "hwloc_topology_support(3)"
name: "hwloc_topology_support"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_topology_support/"
description: "hwloc_topology_support"
---

<p>hwloc_topology_support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>struct hwloc_topology_discovery_support * discovery struct hwloc_topology_cpubind_support * cpubind struct hwloc_topology_membind_support * membind struct hwloc_topology_misc_support * misc</p><h2>Detailed Description</h2>
<p>Set of flags describing actual support for this topology.</p>
<p>This is retrieved with <b>hwloc_topology_get_support()</b> and will be valid until the topology object is destroyed. Note: the values are correct only after discovery.</p> <h2>Field Documentation</h2> <h3>struct <b>hwloc_topology_cpubind_support</b>* hwloc_topology_support::cpubind</h3> <h3>struct <b>hwloc_topology_discovery_support</b>* hwloc_topology_support::discovery</h3> <h3>struct <b>hwloc_topology_membind_support</b>* hwloc_topology_support::membind</h3> <h3>struct <b>hwloc_topology_misc_support</b>* hwloc_topology_support::misc</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
