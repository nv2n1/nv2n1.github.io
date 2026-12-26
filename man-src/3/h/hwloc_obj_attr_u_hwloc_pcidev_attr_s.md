---

title: "hwloc_obj_attr_u_hwloc_pcidev_attr_s(3)"
name: "hwloc_obj_attr_u_hwloc_pcidev_attr_s"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_obj_attr_u_hwloc_pcidev_attr_s/"
description: "hwloc_obj_attr_u::hwloc_pcidev_attr_s"
---

<p>hwloc_obj_attr_u::hwloc_pcidev_attr_s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hwloc.h&gt;</code></pre><h3>Data Fields</h3><p>unsigned short domain unsigned char bus unsigned char dev unsigned char func unsigned short class_id unsigned short vendor_id unsigned short device_id unsigned short subvendor_id unsigned short subdevice_id unsigned char revision float linkspeed</p><h2>Detailed Description</h2>
<p>PCI Device specific Object Attributes.</p> <h2>Field Documentation</h2> <h3>unsigned char hwloc_obj_attr_u::hwloc_pcidev_attr_s::bus</h3>
<p>Bus number (yy in the PCI BDF notation xxxx:yy:zz.t).</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::class_id</h3>
<p>The class number (first two bytes, without the prog_if).</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_pcidev_attr_s::dev</h3>
<p>Device number (zz in the PCI BDF notation xxxx:yy:zz.t).</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::device_id</h3>
<p>Device ID (yyyy in [xxxx:yyyy]).</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::domain</h3>
<p>Domain number (xxxx in the PCI BDF notation xxxx:yy:zz.t). Only 16bits PCI domains are supported by default.</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_pcidev_attr_s::func</h3>
<p>Function number (t in the PCI BDF notation xxxx:yy:zz.t).</p> <h3>float hwloc_obj_attr_u::hwloc_pcidev_attr_s::linkspeed</h3>
<p>Link speed in GB/s. This datarate is the currently configured speed of the entire PCI link (sum of the bandwidth of all PCI lanes in that link). It may change during execution since some devices are able to slow their PCI links down when idle.</p> <h3>unsigned char hwloc_obj_attr_u::hwloc_pcidev_attr_s::revision</h3>
<p>Revision number.</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::subdevice_id</h3>
<p>Sub-Device ID.</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::subvendor_id</h3>
<p>Sub-Vendor ID.</p> <h3>unsigned short hwloc_obj_attr_u::hwloc_pcidev_attr_s::vendor_id</h3>
<p>Vendor ID (xxxx in [xxxx:yyyy]).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
