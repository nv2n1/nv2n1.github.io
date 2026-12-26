---

title: "hwloc_obj_attr_u_hwloc_bridge_attr_s(3)"
name: "hwloc_obj_attr_u_hwloc_bridge_attr_s"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_attr_u_hwloc_bridge_attr_s/"
description: "hwloc_obj_attr_u::hwloc_bridge_attr_s"
---

<p>hwloc_obj_attr_u::hwloc_bridge_attr_s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>union { struct hwloc_pcidev_attr_s pci } upstream hwloc_obj_bridge_type_t upstream_type union { struct { unsigned short domain unsigned char secondary_bus unsigned char subordinate_bus } pci } downstream hwloc_obj_bridge_type_t downstream_type unsigned depth</p><h2>Detailed Description</h2>
<p>Bridge specific Object Attributes.</p> <h2>Field Documentation</h2> <h3>unsigned hwloc_obj_attr_u::hwloc_bridge_attr_s::depth</h3> <h3>unsigned short hwloc_obj_attr_u::hwloc_bridge_attr_s::domain</h3>
<p>Domain number the downstream PCI buses. Only 16bits PCI domains are supported by default.</p> <h3>union { ... } hwloc_obj_attr_u::hwloc_bridge_attr_s::downstream</h3> <h3><b>hwloc_obj_bridge_type_t</b> hwloc_obj_attr_u::hwloc_bridge_attr_s::downstream_type</h3>
<p>Downstream Bridge type.</p> <h3>struct { ... } hwloc_obj_attr_u::hwloc_bridge_attr_s::pci</h3> <h3>struct <b>hwloc_pcidev_attr_s</b> hwloc_obj_attr_u::hwloc_bridge_attr_s::pci</h3>
<p>PCI attribute of the upstream part as a PCI device.</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_bridge_attr_s::secondary_bus</h3>
<p>First PCI bus number below the bridge.</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_bridge_attr_s::subordinate_bus</h3>
<p>Highest PCI bus number below the bridge.</p> <h3>union { ... } hwloc_obj_attr_u::hwloc_bridge_attr_s::upstream</h3> <h3><b>hwloc_obj_bridge_type_t</b> hwloc_obj_attr_u::hwloc_bridge_attr_s::upstream_type</h3>
<p>Upstream Bridge type.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
