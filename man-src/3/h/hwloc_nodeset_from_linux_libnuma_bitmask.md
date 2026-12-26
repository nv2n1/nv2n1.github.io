---

title: "hwloc_nodeset_from_linux_libnuma_bitmask(3)"
name: "hwloc_nodeset_from_linux_libnuma_bitmask"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_nodeset_from_linux_libnuma_bitmask/"
description: "hwlocality_linux_libnuma_bitmask – Interoperability with Linux libnuma bitmask"
---

<p>hwlocality_linux_libnuma_bitmask – Interoperability with Linux libnuma bitmask</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>struct bitmask * hwloc_cpuset_to_linux_libnuma_bitmask (hwloc_topology_t topology, hwloc_const_cpuset_t cpuset)
struct bitmask * hwloc_nodeset_to_linux_libnuma_bitmask (hwloc_topology_t topology, hwloc_const_nodeset_t nodeset)
int hwloc_cpuset_from_linux_libnuma_bitmask (hwloc_topology_t topology, hwloc_cpuset_t cpuset, const struct bitmask *bitmask)
int hwloc_nodeset_from_linux_libnuma_bitmask (hwloc_topology_t topology, hwloc_nodeset_t nodeset, const struct bitmask *bitmask)</code></pre><h2>Detailed Description</h2>
<p>This interface helps converting between Linux libnuma bitmasks and hwloc cpusets and nodesets.</p>

<p><b>Note</b></p>
<p>Topology topology must match the current machine.</p>
<p>The behavior of libnuma is undefined if the kernel is not NUMA-aware. (when CONFIG_NUMA is not set in the kernel configuration). This helper and libnuma may thus not be strictly compatible in this case, which may be detected by checking whether numa_available() returns -1.</p> <h2>Function Documentation</h2> <h3>int hwloc_cpuset_from_linux_libnuma_bitmask (<b>hwloc_topology_t</b> topology, <b>hwloc_cpuset_t</b> cpuset, const struct bitmask * bitmask) [inline]</h3>
<p>Convert libnuma bitmask bitmask into hwloc CPU set cpuset. This function may be used after calling many numa_ functions that use a struct bitmask as an output parameter.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM if some internal reallocation failed.</p> <h3>struct bitmask * hwloc_cpuset_to_linux_libnuma_bitmask (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> cpuset) [inline]</h3>
<p>Convert hwloc CPU set cpuset into the returned libnuma bitmask. The returned bitmask should later be freed with numa_bitmask_free.</p>

<p>This function may be used before calling many numa_ functions that use a struct bitmask as an input parameter.</p>

<p><b>Returns</b></p>
<p>newly allocated struct bitmask, or NULL on error.</p>
<p><b>Note</b></p>
<p>On heterogeneous memory platforms, we may return multiple local NUMA nodes even if libnuma reports only one (usually the first one).</p> <h3>int hwloc_nodeset_from_linux_libnuma_bitmask (<b>hwloc_topology_t</b> topology, <b>hwloc_nodeset_t</b> nodeset, const struct bitmask * bitmask) [inline]</h3>
<p>Convert libnuma bitmask bitmask into hwloc NUMA node set nodeset. This function may be used after calling many numa_ functions that use a struct bitmask as an output parameter.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM if some internal reallocation failed.</p> <h3>struct bitmask * hwloc_nodeset_to_linux_libnuma_bitmask (<b>hwloc_topology_t</b> topology, <b>hwloc_const_nodeset_t</b> nodeset) [inline]</h3>
<p>Convert hwloc NUMA node set nodeset into the returned libnuma bitmask. The returned bitmask should later be freed with numa_bitmask_free.</p>

<p>This function may be used before calling many numa_ functions that use a struct bitmask as an input parameter.</p>

<p><b>Returns</b></p>
<p>newly allocated struct bitmask, or NULL on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
