---

title: "hwloc_nodeset_from_linux_libnuma_ulongs(3)"
name: "hwloc_nodeset_from_linux_libnuma_ulongs"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_nodeset_from_linux_libnuma_ulongs/"
description: "hwlocality_linux_libnuma_ulongs – Interoperability with Linux libnuma unsigned long masks"
---

<p>hwlocality_linux_libnuma_ulongs – Interoperability with Linux libnuma unsigned long masks</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_cpuset_to_linux_libnuma_ulongs (hwloc_topology_t topology, hwloc_const_cpuset_t cpuset, unsigned long *mask, unsigned long *maxnode)
int hwloc_nodeset_to_linux_libnuma_ulongs (hwloc_topology_t topology, hwloc_const_nodeset_t nodeset, unsigned long *mask, unsigned long *maxnode)
int hwloc_cpuset_from_linux_libnuma_ulongs (hwloc_topology_t topology, hwloc_cpuset_t cpuset, const unsigned long *mask, unsigned long maxnode)
int hwloc_nodeset_from_linux_libnuma_ulongs (hwloc_topology_t topology, hwloc_nodeset_t nodeset, const unsigned long *mask, unsigned long maxnode)</code></pre><h2>Detailed Description</h2>
<p>This interface helps converting between Linux libnuma unsigned long masks and hwloc cpusets and nodesets.</p>

<p><b>Note</b></p>
<p>Topology topology must match the current machine.</p>
<p>The behavior of libnuma is undefined if the kernel is not NUMA-aware. (when CONFIG_NUMA is not set in the kernel configuration). This helper and libnuma may thus not be strictly compatible in this case, which may be detected by checking whether numa_available() returns -1.</p> <h2>Function Documentation</h2> <h3>int hwloc_cpuset_from_linux_libnuma_ulongs (<b>hwloc_topology_t</b> topology, <b>hwloc_cpuset_t</b> cpuset, const unsigned long * mask, unsigned long maxnode) [inline]</h3>
<p>Convert the array of unsigned long mask into hwloc CPU set. mask is a array of unsigned long that will be read. maxnode contains the maximal node number that may be read in mask.</p>

<p>This function may be used after calling get_mempolicy or any other function that takes an array of unsigned long as output parameter (and possibly a maximal node number as input parameter).</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if failing an internal reallocation.</p> <h3>int hwloc_cpuset_to_linux_libnuma_ulongs (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> cpuset, unsigned long * mask, unsigned long * maxnode) [inline]</h3>
<p>Convert hwloc CPU set cpuset into the array of unsigned long mask. mask is the array of unsigned long that will be filled. maxnode contains the maximal node number that may be stored in mask. maxnode will be set to the maximal node number that was found, plus one.</p>

<p>This function may be used before calling set_mempolicy, mbind, migrate_pages or any other function that takes an array of unsigned long and a maximal node number as input parameter.</p>

<p><b>Returns</b></p>
<p>0.</p>
<p><b>Note</b></p>
<p>On heterogeneous memory platforms, we may return multiple local NUMA nodes even if libnuma reports only one (usually the first one).</p> <h3>int hwloc_nodeset_from_linux_libnuma_ulongs (<b>hwloc_topology_t</b> topology, <b>hwloc_nodeset_t</b> nodeset, const unsigned long * mask, unsigned long maxnode) [inline]</h3>
<p>Convert the array of unsigned long mask into hwloc NUMA node set. mask is a array of unsigned long that will be read. maxnode contains the maximal node number that may be read in mask.</p>

<p>This function may be used after calling get_mempolicy or any other function that takes an array of unsigned long as output parameter (and possibly a maximal node number as input parameter).</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM if some internal reallocation failed.</p> <h3>int hwloc_nodeset_to_linux_libnuma_ulongs (<b>hwloc_topology_t</b> topology, <b>hwloc_const_nodeset_t</b> nodeset, unsigned long * mask, unsigned long * maxnode) [inline]</h3>
<p>Convert hwloc NUMA node set nodeset into the array of unsigned long mask. mask is the array of unsigned long that will be filled. maxnode contains the maximal node number that may be stored in mask. maxnode will be set to the maximal node number that was found, plus one.</p>

<p>This function may be used before calling set_mempolicy, mbind, migrate_pages or any other function that takes an array of unsigned long and a maximal node number as input parameter.</p>

<p><b>Returns</b></p>
<p>0.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
