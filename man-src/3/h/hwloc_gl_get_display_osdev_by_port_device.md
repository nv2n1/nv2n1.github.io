---

title: "hwloc_gl_get_display_osdev_by_port_device(3)"
name: "hwloc_gl_get_display_osdev_by_port_device"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwloc_gl_get_display_osdev_by_port_device/"
description: "hwlocality_gl – Interoperability with OpenGL displays"
---

<p>hwlocality_gl – Interoperability with OpenGL displays</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>hwloc_obj_t hwloc_gl_get_display_osdev_by_port_device (hwloc_topology_t topology, unsigned port, unsigned device)
hwloc_obj_t hwloc_gl_get_display_osdev_by_name (hwloc_topology_t topology, const char *name)
int hwloc_gl_get_display_by_osdev (hwloc_topology_t topology, hwloc_obj_t osdev, unsigned *port, unsigned *device)</code></pre><h2>Detailed Description</h2>
<p>This interface offers ways to retrieve topology information about OpenGL displays.</p>

<p>Only the NVIDIA display locality information is currently available, using the NV-CONTROL X11 extension and the NVCtrl library.</p>

<p>This code may hang when trying to connect to the X server. Hence the GL component is disabled unless HWLOC_GL=1 in the environment.</p> <h2>Function Documentation</h2> <h3>int hwloc_gl_get_display_by_osdev (<b>hwloc_topology_t</b> topology, <b>hwloc_obj_t</b> osdev, unsigned * port, unsigned * device) [inline]</h3>
<p>Get the OpenGL display port and device corresponding to the given hwloc OS object. Retrieves the OpenGL display port (server) in port and device (screen) in screen that correspond to the given hwloc OS device object.</p>

<p><b>Returns</b></p>
<p>0 on success.</p>
<p>-1 if none could be found.</p> <p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection and the GL component must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The GL backend creating these OS devices is disabled by default since it may cause hwloc to hang when trying to connect to the X server. Set HWLOC_GL=1 in the environment to reenable it.</p> <h3><b>hwloc_obj_t</b> hwloc_gl_get_display_osdev_by_name (<b>hwloc_topology_t</b> topology, const char * name) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the OpenGL display given by name.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the OpenGL display whose name is name, built as &quot;:port.device&quot; such as &quot;:0.0&quot; .</p>
<p>NULL if none could be found.</p> <p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection and the GL component must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The GL backend creating these OS devices is disabled by default since it may cause hwloc to hang when trying to connect to the X server. Set HWLOC_GL=1 in the environment to reenable it.</p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object (unless PCI devices are filtered out).</p> <h3><b>hwloc_obj_t</b> hwloc_gl_get_display_osdev_by_port_device (<b>hwloc_topology_t</b> topology, unsigned port, unsigned device) [inline]</h3>
<p>Get the hwloc OS device object corresponding to the OpenGL display given by port and device index.</p>
<p><b>Returns</b></p>
<p>The hwloc OS device object describing the OpenGL display whose port (server) is port and device (screen) is device.</p>
<p>NULL if none could be found.</p> <p>The topology topology does not necessarily have to match the current machine. For instance the topology may be an XML import of a remote host. I/O devices detection and the GL component must be enabled in the topology.</p>

<p><b>Note</b></p>
<p>The GL backend creating these OS devices is disabled by default since it may cause hwloc to hang when trying to connect to the X server. Set HWLOC_GL=1 in the environment to reenable it.</p>
<p>The corresponding PCI device object can be obtained by looking at the OS device parent object (unless PCI devices are filtered out).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
