---

title: "hwloc_ibv_get_device_osdev_by_name(3)"
name: "hwloc_ibv_get_device_osdev_by_name"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_ibv_get_device_osdev_by_name/"
description: "hwlocality_openfabrics – Interoperability with OpenFabrics"
---

<p>hwlocality_openfabrics – Interoperability with OpenFabrics</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_ibv_get_device_cpuset (hwloc_topology_t topology, struct ibv_device *ibdev, hwloc_cpuset_t set)
hwloc_obj_t hwloc_ibv_get_device_osdev_by_name (hwloc_topology_t topology, const char *ibname)
hwloc_obj_t hwloc_ibv_get_device_osdev (hwloc_topology_t topology, struct ibv_device *ibdev)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to retrieve topology information about OpenFabrics devices (InfiniBand, Omni-Path, usNIC, etc).</p> <h2>Function Documentation</h2> <h3>int hwloc_ibv_get_device_cpuset (<b>hwloc_topology_t</b> topology, struct ibv_device * ibdev, <b>hwloc_cpuset_t</b> set) [inline]</h3>
<p>Get the CPU set of processors that are physically close to device ibdev. Store in set the CPU-set describing the locality of the OpenFabrics device ibdev (InfiniBand, etc).</p>

<p>Topology topology and device ibdev must match the local machine. I/O devices detection is not needed in the topology.</p>

<p>The function only returns the locality of the device. If more information about the device is needed, OS objects should be used instead, see <b>hwloc_ibv_get_device_osdev()</b> and <b>hwloc_ibv_get_device_osdev_by_name()</b>.</p>

<p>This function is currently only implemented in a meaningful way for Linux; other systems will simply get the cpuset of the entire topology.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if device information could not be found.</p> <h3><b>hwloc_obj_t</b> hwloc_ibv_get_device_osdev (<b>hwloc_topology_t</b> topology, struct ibv_device * ibdev) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the OpenFabrics device ibdev.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the OpenFabrics device ibdev (InfiniBand, etc).</p>
<p>NULL if none could be found.</p> <p>Topology topology and device ibdev must match the local machine. I/O devices detection must be enabled in the topology. If not, the locality of the object may still be found using <b>hwloc_ibv_get_device_cpuset()</b>.</p>

<p><b>Note</b></p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object.</p> <h3><b>hwloc_obj_t</b> hwloc_ibv_get_device_osdev_by_name (<b>hwloc_topology_t</b> topology, const char * ibname) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the OpenFabrics device named ibname.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the OpenFabrics device (InfiniBand, Omni-Path, usNIC, etc) whose name is ibname (mlx5_0, hfi1_0, usnic_0, qib0, etc).</p>
<p>NULL if none could be found.</p> <p>The name ibname is usually obtained from ibv_get_device_name().</p>

<p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
