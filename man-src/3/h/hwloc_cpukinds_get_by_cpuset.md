---
title: "hwloc_cpukinds_get_by_cpuset(3)"
name: "hwloc_cpukinds_get_by_cpuset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_cpukinds_get_by_cpuset/"
description: "hwlocality_cpukinds – Kinds of CPU cores"
---

<p>hwlocality_cpukinds – Kinds of CPU cores</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_cpukinds_get_nr (hwloc_topology_t topology, unsigned long flags)
int hwloc_cpukinds_get_by_cpuset (hwloc_topology_t topology, hwloc_const_bitmap_t cpuset, unsigned long flags)
int hwloc_cpukinds_get_info (hwloc_topology_t topology, unsigned kind_index, hwloc_bitmap_t cpuset, int *efficiency, unsigned *nr_infos, struct hwloc_info_s **infos, unsigned long flags)
int hwloc_cpukinds_register (hwloc_topology_t topology, hwloc_bitmap_t cpuset, int forced_efficiency, unsigned nr_infos, struct hwloc_info_s *infos, unsigned long flags)</code></pre><h2>Detailed Description</h2>
<p>Platforms with heterogeneous CPUs may have some cores with different features or frequencies. This API exposes identical PUs in sets called CPU kinds. Each PU of the topology may only be in a single kind.</p>

<p>The number of kinds may be obtained with <b>hwloc_cpukinds_get_nr()</b>. If the platform is homogeneous, there may be a single kind with all PUs. If the platform or operating system does not expose any information about CPU cores, there may be no kind at all.</p>

<p>The index of the kind that describes a given CPU set (if any, and not partially) may be obtained with <b>hwloc_cpukinds_get_by_cpuset()</b>.</p>

<p>From the index of a kind, it is possible to retrieve information with <b>hwloc_cpukinds_get_info()</b>: an abstracted efficiency value, and an array of info attributes (for instance the &quot;CoreType&quot; and &quot;FrequencyMaxMHz&quot;, see <b>CPU Kinds</b>).</p>

<p>A higher efficiency value means greater intrinsic performance (and possibly less performance/power efficiency). Kinds with lower efficiency values are ranked first: Passing 0 as kind_index to <b>hwloc_cpukinds_get_info()</b> will return information about the CPU kind with lower performance but higher energy-efficiency. Higher kind_index values would rather return information about power-hungry high-performance cores.</p>

<p>When available, efficiency values are gathered from the operating system. If so, cpukind_efficiency is set in the struct <b>hwloc_topology_discovery_support</b> array. This is currently available on Windows 10, Mac OS X (Darwin), and on some Linux platforms where core &quot;capacity&quot; is exposed in sysfs.</p>

<p>If the operating system does not expose core efficiencies natively, hwloc tries to compute efficiencies by comparing CPU kinds using frequencies (on ARM), or core types and frequencies (on other architectures). The environment variable HWLOC_CPUKINDS_RANKING may be used to change this heuristics, see <b>Environment variables for tweaking hwloc heuristics</b>.</p>

<p>If hwloc fails to rank any kind, for instance because the operating system does not expose efficiencies and core frequencies, all kinds will have an unknown efficiency (-1), and they are not indexed/ordered in any specific way.</p> <h2>Function Documentation</h2> <h3>int hwloc_cpukinds_get_by_cpuset (<b>hwloc_topology_t</b> topology, <b>hwloc_const_bitmap_t</b> cpuset, unsigned long flags)</h3>
<p>Get the index of the CPU kind that contains CPUs listed in cpuset. flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>The index of the CPU kind (positive integer or 0) on success.</p>
<p>-1 with errno set to EXDEV if cpuset is only partially included in the some kind.</p>

<p>-1 with errno set to ENOENT if cpuset is not included in any kind, even partially.</p>

<p>-1 with errno set to EINVAL if parameters are invalid.</p> <h3>int hwloc_cpukinds_get_info (<b>hwloc_topology_t</b> topology, unsigned kind_index, <b>hwloc_bitmap_t</b> cpuset, int * efficiency, unsigned * nr_infos, struct <b>hwloc_info_s</b> ** infos, unsigned long flags)</h3>
<p>Get the CPU set and infos about a CPU kind in the topology. kind_index identifies one kind of CPU between 0 and the number of kinds returned by <b>hwloc_cpukinds_get_nr()</b> minus 1.</p>

<p>If not NULL, the bitmap cpuset will be filled with the set of PUs of this kind.</p>

<p>The integer pointed by efficiency, if not NULL will, be filled with the ranking of this kind of CPU in term of efficiency (see above). It ranges from 0 to the number of kinds (as reported by <b>hwloc_cpukinds_get_nr()</b>) minus 1.</p>

<p>Kinds with lower efficiency are reported first.</p>

<p>If there is a single kind in the topology, its efficiency 0. If the efficiency of some kinds of cores is unknown, the efficiency of all kinds is set to -1, and kinds are reported in no specific order.</p>

<p>The array of info attributes (for instance the &quot;CoreType&quot;, &quot;FrequencyMaxMHz&quot; or &quot;FrequencyBaseMHz&quot;, see <b>CPU Kinds</b>) and its length are returned in infos or nr_infos. The array belongs to the topology, it should not be freed or modified.</p>

<p>If nr_infos or infos is NULL, no info is returned.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to ENOENT if kind_index does not match any CPU kind.</p>

<p>-1 with errno set to EINVAL if parameters are invalid.</p> <h3>int hwloc_cpukinds_get_nr (<b>hwloc_topology_t</b> topology, unsigned long flags)</h3>
<p>Get the number of different kinds of CPU cores in the topology. flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>The number of CPU kinds (positive integer) on success.</p>
<p>0 if no information about kinds was found.</p>

<p>-1 with errno set to EINVAL if flags is invalid.</p> <h3>int hwloc_cpukinds_register (<b>hwloc_topology_t</b> topology, <b>hwloc_bitmap_t</b> cpuset, int forced_efficiency, unsigned nr_infos, struct <b>hwloc_info_s</b> * infos, unsigned long flags)</h3>
<p>Register a kind of CPU in the topology. Mark the PUs listed in cpuset as being of the same kind with respect to the given attributes.</p>

<p>forced_efficiency should be -1 if unknown. Otherwise it is an abstracted efficiency value to enforce the ranking of all kinds if all of them have valid (and different) efficiencies.</p>

<p>The array infos of size nr_infos may be used to provide info names and values describing this kind of PUs.</p>

<p>flags must be 0 for now.</p>

<p>Parameters cpuset and infos will be duplicated internally, the caller is responsible for freeing them.</p>

<p>If cpuset overlaps with some existing kinds, those might get modified or split. For instance if existing kind A contains PUs 0 and 1, and one registers another kind for PU 1 and 2, there will be 3 resulting kinds: existing kind A is restricted to only PU 0; new kind B contains only PU 1 and combines information from A and from the newly-registered kind; new kind C contains only PU 2 and only gets information from the newly-registered kind.</p>

<p><b>Note</b></p>
<p>The efficiency forced_efficiency provided to this function may be different from the one reported later by <b>hwloc_cpukinds_get_info()</b> because hwloc will scale efficiency values down to between 0 and the number of kinds minus 1.</p>
<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 with errno set to EINVAL if some parameters are invalid, for instance if cpuset is NULL or empty.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
