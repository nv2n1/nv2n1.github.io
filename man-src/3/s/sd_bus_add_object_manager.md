---
title: "sd_bus_add_object_manager(3)"
name: "sd_bus_add_object_manager"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_add_object_manager/"
description: "sd_bus_add_object_manager – Add a D-Bus object manager for a D-Bus object sub-tree"
---

<p>sd_bus_add_object_manager – Add a D-Bus object manager for a D-Bus object sub-tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_add_object_manager(sd_bus *bus, sd_bus_slot **slot, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_add_object_manager()</b> installs a handler for the given path that implements the <b>GetManagedObjects()</b> method of the <b>org.freedesktop.DBus.ObjectManager</b> interface. See <b>org.freedesktop.DBus.ObjectManager</b>[1] for more information.</p>
<p>To implement the <b>InterfacesAdded</b> and <b>InterfacesRemoved</b> signals of the <b>org.freedesktop.DBus.ObjectManager</b> interface, call <b>sd_bus_emit_interfaces_added</b>(3) and <b>sd_bus_emit_interfaces_removed</b>(3) whenever interfaces are added or removed from the sub-tree, respectively.</p>
<p>When <b>sd_bus_add_object_manager()</b> succeeds, a slot is created internally. If the output parameter <i>slot</i> is <b>NULL</b>, a &quot;floating&quot; slot object is created, see <b>sd_bus_slot_set_floating</b>(3). Otherwise, a pointer to the slot object is returned. In that case, the reference to the slot object should be dropped when the object manager is not needed anymore, see <b>sd_bus_slot_unref</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_add_object_manager()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>One of the required parameters is <b>NULL</b> or <i>path</i> is not a valid object path.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_add_object_manager()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>sd-bus</b>(3), <b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b>sd_bus_add_object_vtable</b>(3), <b>sd_bus_emit_interfaces_added</b>(3), <b>sd_bus_slot_unref</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>org.freedesktop.DBus.ObjectManager</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#standard-interfaces-objectmanager</p>
