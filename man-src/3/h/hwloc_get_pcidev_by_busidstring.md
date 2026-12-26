---

title: "hwloc_get_pcidev_by_busidstring(3)"
name: "hwloc_get_pcidev_by_busidstring"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_get_pcidev_by_busidstring/"
description: "hwlocality_advanced_io – Finding I/O objects"
---

<p>hwlocality_advanced_io – Finding I/O objects</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_obj_t hwloc_get_non_io_ancestor_obj (hwloc_topology_t topology, hwloc_obj_t ioobj)
hwloc_obj_t hwloc_get_next_pcidev (hwloc_topology_t topology, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_pcidev_by_busid (hwloc_topology_t topology, unsigned domain, unsigned bus, unsigned dev, unsigned func)
hwloc_obj_t hwloc_get_pcidev_by_busidstring (hwloc_topology_t topology, const char *busid)
hwloc_obj_t hwloc_get_next_osdev (hwloc_topology_t topology, hwloc_obj_t prev)
hwloc_obj_t hwloc_get_next_bridge (hwloc_topology_t topology, hwloc_obj_t prev)
int hwloc_bridge_covers_pcibus (hwloc_obj_t bridge, unsigned domain, unsigned bus)</code></pre> <h2>Function Documentation</h2> <h3>int hwloc_bridge_covers_pcibus (<b>hwloc_obj_t</b> bridge, unsigned domain, unsigned bus) [inline]</h3> <h3><b>hwloc_obj_t</b> hwloc_get_next_bridge (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Get the next bridge in the system.</p>
<p><b>Returns</b></p>
<p>the first bridge if prev is NULL.</p>
<p>the next bridge if prev is not NULL.</p>

<p>NULL if there is no next bridge.</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_osdev (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Get the next OS device in the system.</p>
<p><b>Returns</b></p>
<p>the first OS device if prev is NULL.</p>
<p>the next OS device if prev is not NULL.</p>

<p>NULL if there is no next OS device.</p> <h3><b>hwloc_obj_t</b> hwloc_get_next_pcidev (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> prev) [inline]</h3>
<p>Get the next PCI device in the system.</p>
<p><b>Returns</b></p>
<p>the first PCI device if prev is NULL.</p>
<p>the next PCI device if prev is not NULL.</p>

<p>NULL if there is no next PCI device.</p> <h3><b>hwloc_obj_t</b> hwloc_get_non_io_ancestor_obj (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> ioobj) [inline]</h3>
<p>Get the first non-I/O ancestor object. Given the I/O object ioobj, find the smallest non-I/O ancestor object. This object (normal or memory) may then be used for binding because it has non-NULL CPU and node sets and because its locality is the same as ioobj.</p>

<p><b>Returns</b></p>
<p>a non-I/O object.</p>
<p><b>Note</b></p>
<p>This function cannot return NULL.</p>
<p>The resulting object is usually a normal object but it could also be a memory object (e.g. NUMA node) in future platforms if I/O objects ever get attached to memory instead of CPUs.</p> <h3><b>hwloc_obj_t</b> hwloc_get_pcidev_by_busid (<b>hwloc_topology_t</b> topology, unsigned domain, unsigned bus, unsigned dev, unsigned func) [inline]</h3>
<p>Find the PCI device object matching the PCI bus id given domain, bus device and function PCI bus id.</p>
<p><b>Returns</b></p>
<p>a matching PCI device object if any, NULL otherwise.</p> <h3><b>hwloc_obj_t</b> hwloc_get_pcidev_by_busidstring (<b>hwloc_topology_t</b> topology, const char * busid) [inline]</h3>
<p>Find the PCI device object matching the PCI bus id given as a string xxxx:yy:zz.t or yy:zz.t.</p>
<p><b>Returns</b></p>
<p>a matching PCI device object if any, NULL otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
