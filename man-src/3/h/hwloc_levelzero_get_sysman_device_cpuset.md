---
title: "hwloc_levelzero_get_sysman_device_cpuset(3)"
name: "hwloc_levelzero_get_sysman_device_cpuset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_levelzero_get_sysman_device_cpuset/"
description: "hwlocality_levelzero – Interoperability with the oneAPI Level Zero interface."
---

<p>hwlocality_levelzero – Interoperability with the oneAPI Level Zero interface.</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_levelzero_get_device_cpuset (hwloc_topology_t topology, ze_device_handle_t device, hwloc_cpuset_t set)
int hwloc_levelzero_get_sysman_device_cpuset (hwloc_topology_t topology, zes_device_handle_t device, hwloc_cpuset_t set)
hwloc_obj_t hwloc_levelzero_get_device_osdev (hwloc_topology_t topology, ze_device_handle_t device)
hwloc_obj_t hwloc_levelzero_get_sysman_device_osdev (hwloc_topology_t topology, zes_device_handle_t device)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to retrieve topology information about devices managed by the Level Zero API, both for main Core devices (ZE API) and the Sysman devices (ZES API).</p> <h2>Function Documentation</h2> <h3>int hwloc_levelzero_get_device_cpuset (<b>hwloc_topology_t</b> topology, ze_device_handle_t device, <b>hwloc_cpuset_t</b> set) [inline]</h3>
<p>Get the CPU set of logical processors that are physically close to the Level Zero device device. Store in set the CPU-set describing the locality of the Level Zero device device.</p>

<p>Topology topology and device device must match the local machine. The Level Zero library must have been initialized with zeInit(). I/O devices detection and the Level Zero component are not needed in the topology.</p>

<p>The function only returns the locality of the device. If more information about the device is needed, OS objects should be used instead, see <b>hwloc_levelzero_get_device_osdev()</b>.</p>

<p>This function is currently only implemented in a meaningful way for Linux; other systems will simply get the cpuset of the entire topology.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if device information could not be found.</p> <p><b>Note</b></p>
<p>zeDevicePciGetPropertiesExt() must be supported, or the entire machine locality will be returned.</p> <h3><b>hwloc_obj_t</b> hwloc_levelzero_get_device_osdev (<b>hwloc_topology_t</b> topology, ze_device_handle_t device) [inline]</h3>
<p>Get the hwloc OS device object corresponding to Level Zero device device.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object that describes the given Level Zero device device.</p>
<p>NULL if none could be found.</p> <p>Topology topology and device dv_ind must match the local machine. The Level Zero library must have been initialized with zeInit(). I/O devices detection and the Level Zero component must be enabled in the topology. If not, the locality of the object may still be found using <b>hwloc_levelzero_get_device_cpuset()</b>.</p>

<p><b>Note</b></p>
<p>If the input ZE device is actually a subdevice, then its parent (root device) is actually translated, i.e. the main hwloc OS device is returned instead of one of its children.</p>
<p>The corresponding hwloc PCI device may be found by looking at the result parent pointer (unless PCI devices are filtered out).</p>

<p>zeDevicePciGetPropertiesExt() must be supported.</p> <h3>int hwloc_levelzero_get_sysman_device_cpuset (<b>hwloc_topology_t</b> topology, zes_device_handle_t device, <b>hwloc_cpuset_t</b> set) [inline]</h3>
<p>Get the CPU set of logical processors that are physically close to the Level Zero Sysman device device. Store in set the CPU-set describing the locality of the Level Zero device device.</p>

<p>Topology topology and device device must match the local machine. The Level Zero library must have been initialized with Sysman enabled with zesInit(). I/O devices detection and the Level Zero component are not needed in the topology.</p>

<p>The function only returns the locality of the device. If more information about the device is needed, OS objects should be used instead, see <b>hwloc_levelzero_get_device_osdev()</b>.</p>

<p>This function is currently only implemented in a meaningful way for Linux; other systems will simply get the cpuset of the entire topology.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if device information could not be found.</p> <h3><b>hwloc_obj_t</b> hwloc_levelzero_get_sysman_device_osdev (<b>hwloc_topology_t</b> topology, zes_device_handle_t device) [inline]</h3>
<p>Get the hwloc OS device object corresponding to Level Zero Sysman device device.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object that describes the given Level Zero device device.</p>
<p>NULL if none could be found.</p> <p>Topology topology and device dv_ind must match the local machine. The Level Zero library must have been initialized with Sysman enabled with zesInit(). I/O devices detection and the Level Zero component must be enabled in the topology. If not, the locality of the object may still be found using <b>hwloc_levelzero_get_device_cpuset()</b>.</p>

<p><b>Note</b></p>
<p>If the input ZES device is actually a subdevice, then its parent (root device) is actually translated, i.e. the main hwloc OS device is returned instead of one of its children.</p>
<p>The corresponding hwloc PCI device may be found by looking at the result parent pointer (unless PCI devices are filtered out).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
