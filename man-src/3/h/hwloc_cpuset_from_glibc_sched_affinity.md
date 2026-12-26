---

title: "hwloc_cpuset_from_glibc_sched_affinity(3)"
name: "hwloc_cpuset_from_glibc_sched_affinity"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_cpuset_from_glibc_sched_affinity/"
description: "hwlocality_glibc_sched – Interoperability with glibc sched affinity"
---

<p>hwlocality_glibc_sched – Interoperability with glibc sched affinity</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_cpuset_to_glibc_sched_affinity (hwloc_topology_t topology, hwloc_const_cpuset_t hwlocset, cpu_set_t *schedset, size_t schedsetsize)
int hwloc_cpuset_from_glibc_sched_affinity (hwloc_topology_t topology, hwloc_cpuset_t hwlocset, const cpu_set_t *schedset, size_t schedsetsize)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to convert between hwloc cpusets and glibc cpusets such as those manipulated by sched_getaffinity() or pthread_attr_setaffinity_np().</p>

<p><b>Note</b></p>
<p>Topology topology must match the current machine.</p> <h2>Function Documentation</h2> <h3>int hwloc_cpuset_from_glibc_sched_affinity (<b>hwloc_topology_t</b> topology, <b>hwloc_cpuset_t</b> hwlocset, const cpu_set_t * schedset, size_t schedsetsize) [inline]</h3>
<p>Convert glibc sched affinity CPU set schedset into hwloc CPU set. This function may be used before calling sched_setaffinity or any other function that takes a cpu_set_t as input parameter.</p>

<p>schedsetsize should be sizeof(cpu_set_t) unless schedset was dynamically allocated with CPU_ALLOC</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOMEM if some internal reallocation failed.</p> <h3>int hwloc_cpuset_to_glibc_sched_affinity (<b>hwloc_topology_t</b> topology, <b>hwloc_const_cpuset_t</b> hwlocset, cpu_set_t * schedset, size_t schedsetsize) [inline]</h3>
<p>Convert hwloc CPU set toposet into glibc sched affinity CPU set schedset. This function may be used before calling sched_setaffinity or any other function that takes a cpu_set_t as input parameter.</p>

<p>schedsetsize should be sizeof(cpu_set_t) unless schedset was dynamically allocated with CPU_ALLOC</p>

<p><b>Returns</b></p>
<p>0.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
