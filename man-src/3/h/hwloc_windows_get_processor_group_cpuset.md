---
title: "hwloc_windows_get_processor_group_cpuset(3)"
name: "hwloc_windows_get_processor_group_cpuset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_windows_get_processor_group_cpuset/"
description: "hwlocality_windows – Windows-specific helpers"
---

<p>hwlocality_windows – Windows-specific helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_windows_get_nr_processor_groups (hwloc_topology_t topology, unsigned long flags)
int hwloc_windows_get_processor_group_cpuset (hwloc_topology_t topology, unsigned pg_index, hwloc_cpuset_t cpuset, unsigned long flags)</code></pre><h2>Detailed Description</h2>
<p>These functions query Windows processor groups. These groups partition the operating system into virtual sets of up to 64 neighbor PUs. Threads and processes may only be bound inside a single group. Although Windows processor groups may be exposed in the hwloc hierarchy as hwloc Groups, they are also often merged into existing hwloc objects such as NUMA nodes or Packages. This API provides explicit information about Windows processor groups so that applications know whether binding to a large set of PUs may fail because it spans over multiple Windows processor groups.</p> <h2>Function Documentation</h2> <h3>int hwloc_windows_get_nr_processor_groups (<b>hwloc_topology_t</b> topology, unsigned long flags)</h3>
<p>Get the number of Windows processor groups. flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>at least 1 on success.</p>
<p>-1 on error, for instance if the topology does not match the current system (e.g. loaded from another machine through XML).</p> <h3>int hwloc_windows_get_processor_group_cpuset (<b>hwloc_topology_t</b> topology, unsigned pg_index, <b>hwloc_cpuset_t</b> cpuset, unsigned long flags)</h3>
<p>Get the CPU-set of a Windows processor group. Get the set of PU included in the processor group specified by pg_index. pg_index must be between 0 and the value returned by <b>hwloc_windows_get_nr_processor_groups()</b> minus 1.</p>

<p>flags must be 0 for now.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if pg_index is invalid, or if the topology does not match the current system (e.g. loaded from another machine through XML).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
