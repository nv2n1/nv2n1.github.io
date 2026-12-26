---

title: "hwlocality_helper_distribute(3)"
name: "hwlocality_helper_distribute"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwlocality_helper_distribute/"
description: "hwlocality_helper_distribute – Distributing items over a topology"
---

<p>hwlocality_helper_distribute – Distributing items over a topology</p> <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum hwloc_distrib_flags_e { HWLOC_DISTRIB_FLAG_REVERSE }</p><h3>Functions</h3><pre><code>int hwloc_distrib (hwloc_topology_t topology, hwloc_obj_t *roots, unsigned n_roots, hwloc_cpuset_t *set, unsigned n, int until, unsigned long flags)</code></pre> <h2>Enumeration Type Documentation</h2> <h3>enum <b>hwloc_distrib_flags_e</b></h3>
<p>Flags to be given to <b>hwloc_distrib()</b>.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>HWLOC_DISTRIB_FLAG_REVERSE </i></b></dt> 
<dd>Distrib in reverse order, starting from the last objects.</dd>
</dl> <h2>Function Documentation</h2> <h3>int hwloc_distrib (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> * roots, unsigned n_roots, <b>hwloc_cpuset_t</b> * set, unsigned n, int until, unsigned long flags) [inline]</h3>
<p>Distribute n items over the topology under roots. Array set will be filled with n cpusets recursively distributed linearly over the topology under objects roots, down to depth until (which can be INT_MAX to distribute down to the finest level).</p>

<p>n_roots is usually 1 and roots only contains the topology root object so as to distribute over the entire topology.</p>

<p>This is typically useful when an application wants to distribute n threads over a machine, giving each of them as much private cache as possible and keeping them locally in number order.</p>

<p>The caller may typically want to also call <b>hwloc_bitmap_singlify()</b> before binding a thread so that it does not move at all.</p>

<p>flags should be 0 or a OR'ed set of <b>hwloc_distrib_flags_e</b>.</p>

<p><b>Returns</b></p>
<p>0 on success, -1 on error.</p>
<p><b>Note</b></p>
<p>On hybrid CPUs (or asymmetric platforms), distribution may be suboptimal since the number of cores or PUs inside packages or below caches may vary (the top-down recursive partitioning ignores these numbers until reaching their levels). Hence it is recommended to distribute only inside a single homogeneous domain. For instance on a CPU with energy-efficient E-cores and high-performance P-cores, one should distribute separately N tasks on E-cores and M tasks on P-cores instead of trying to distribute directly M+N tasks on the entire CPUs.</p>
<p>This function requires the roots objects to have a CPU set.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
