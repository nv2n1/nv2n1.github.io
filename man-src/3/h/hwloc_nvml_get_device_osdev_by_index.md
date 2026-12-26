---

title: "hwloc_nvml_get_device_osdev_by_index(3)"
name: "hwloc_nvml_get_device_osdev_by_index"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_nvml_get_device_osdev_by_index/"
description: "hwlocality_nvml – Interoperability with the NVIDIA Management Library"
---

<p>hwlocality_nvml – Interoperability with the NVIDIA Management Library</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_nvml_get_device_cpuset (hwloc_topology_t topology, nvmlDevice_t device, hwloc_cpuset_t set)
hwloc_obj_t hwloc_nvml_get_device_osdev_by_index (hwloc_topology_t topology, unsigned idx)
hwloc_obj_t hwloc_nvml_get_device_osdev (hwloc_topology_t topology, nvmlDevice_t device)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to retrieve topology information about devices managed by the NVIDIA Management Library (NVML).</p> <h2>Function Documentation</h2> <h3>int hwloc_nvml_get_device_cpuset (<b>hwloc_topology_t</b> topology, nvmlDevice_t device, <b>hwloc_cpuset_t</b> set) [inline]</h3>
<p>Get the CPU set of processors that are physically close to NVML device device. Store in set the CPU-set describing the locality of the NVML device device.</p>

<p>Topology topology and device device must match the local machine. I/O devices detection and the NVML component are not needed in the topology.</p>

<p>The function only returns the locality of the device. If more information about the device is needed, OS objects should be used instead, see <b>hwloc_nvml_get_device_osdev()</b> and <b>hwloc_nvml_get_device_osdev_by_index()</b>.</p>

<p>This function is currently only implemented in a meaningful way for Linux; other systems will simply get the cpuset of the entire topology.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if device information could not be found.</p> <h3><b>hwloc_obj_t</b> hwloc_nvml_get_device_osdev (<b>hwloc_topology_t</b> topology, nvmlDevice_t device) [inline]</h3>
<p>Get the hwloc OS device object corresponding to NVML device device.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object that describes the given NVML device device.</p>
<p>NULL if none could be found.</p> <p>Topology topology and device device must match the local machine. I/O devices detection and the NVML component must be enabled in the topology. If not, the locality of the object may still be found using <b>hwloc_nvml_get_device_cpuset()</b>.</p>

<p><b>Note</b></p>
<p>The corresponding hwloc PCI device may be found by looking at the result parent pointer (unless PCI devices are filtered out).</p> <h3><b>hwloc_obj_t</b> hwloc_nvml_get_device_osdev_by_index (<b>hwloc_topology_t</b> topology, unsigned idx) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the NVML device whose index is idx.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the NVML device whose index is idx.</p>
<p>NULL if none could be found.</p> <p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection and the NVML component must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object (unless PCI devices are filtered out).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
