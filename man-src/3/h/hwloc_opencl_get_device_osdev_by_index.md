---

title: "hwloc_opencl_get_device_osdev_by_index(3)"
name: "hwloc_opencl_get_device_osdev_by_index"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_opencl_get_device_osdev_by_index/"
description: "hwlocality_opencl – Interoperability with OpenCL"
---

<p>hwlocality_opencl – Interoperability with OpenCL</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int hwloc_opencl_get_device_pci_busid (cl_device_id device, unsigned *domain, unsigned *bus, unsigned *dev, unsigned *func)
int hwloc_opencl_get_device_cpuset (hwloc_topology_t topology, cl_device_id device, hwloc_cpuset_t set)
hwloc_obj_t hwloc_opencl_get_device_osdev_by_index (hwloc_topology_t topology, unsigned platform_index, unsigned device_index)
hwloc_obj_t hwloc_opencl_get_device_osdev (hwloc_topology_t topology, cl_device_id device)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to retrieve topology information about OpenCL devices.</p>

<p>Only AMD and NVIDIA OpenCL implementations currently offer useful locality information about their devices.</p> <h2>Function Documentation</h2> <h3>int hwloc_opencl_get_device_cpuset (<b>hwloc_topology_t</b> topology, cl_device_id device, <b>hwloc_cpuset_t</b> set) [inline]</h3>
<p>Get the CPU set of processors that are physically close to OpenCL device device. Store in set the CPU-set describing the locality of the OpenCL device device.</p>

<p>Topology topology and device device must match the local machine. I/O devices detection and the OpenCL component are not needed in the topology.</p>

<p>The function only returns the locality of the device. If more information about the device is needed, OS objects should be used instead, see <b>hwloc_opencl_get_device_osdev()</b> and <b>hwloc_opencl_get_device_osdev_by_index()</b>.</p>

<p>This function is currently only implemented in a meaningful way for Linux with the AMD or NVIDIA OpenCL implementation; other systems will simply get the cpuset of the entire topology.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if the device could not be found.</p> <h3><b>hwloc_obj_t</b> hwloc_opencl_get_device_osdev (<b>hwloc_topology_t</b> topology, cl_device_id device) [inline]</h3>
<p>Get the hwloc OS device object corresponding to OpenCL device deviceX.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object corresponding to the given OpenCL device device.</p>
<p>NULL if none could be found, for instance if required OpenCL attributes are not available.</p> <p>This function currently only works on AMD and NVIDIA OpenCL devices that support relevant OpenCL extensions. <b>hwloc_opencl_get_device_osdev_by_index()</b> should be preferred whenever possible, i.e. when platform and device index are known.</p>

<p>Topology topology and device device must match the local machine. I/O devices detection and the OpenCL component must be enabled in the topology. If not, the locality of the object may still be found using <b>hwloc_opencl_get_device_cpuset()</b>.</p>

<p><b>Note</b></p>
<p>This function cannot work if PCI devices are filtered out.</p>
<p>The corresponding hwloc PCI device may be found by looking at the result parent pointer (unless PCI devices are filtered out).</p> <h3><b>hwloc_obj_t</b> hwloc_opencl_get_device_osdev_by_index (<b>hwloc_topology_t</b> topology, unsigned platform_index, unsigned device_index) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the OpenCL device for the given indexes.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the OpenCL device whose platform index is platform_index, and whose device index within this platform if device_index.</p>
<p>NULL if there is none.</p> <p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection and the OpenCL component must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object (unless PCI devices are filtered out).</p> <h3>int hwloc_opencl_get_device_pci_busid (cl_device_id device, unsigned * domain, unsigned * bus, unsigned * dev, unsigned * func) [inline]</h3>
<p>Return the domain, bus and device IDs of the OpenCL device device. Device device must match the local machine.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 on error, for instance if device information could not be found.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
