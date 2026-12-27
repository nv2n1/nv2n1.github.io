---
title: "sd_bus_add_node_enumerator(3)"
name: "sd_bus_add_node_enumerator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_add_node_enumerator/"
description: "sd_bus_add_node_enumerator – Add a node enumerator for a D-Bus object path prefix"
---

<p>sd_bus_add_node_enumerator – Add a node enumerator for a D-Bus object path prefix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_node_enumerator_t)(sd_bus *bus, const char *prefix, void *userdata, char ***ret_nodes, sd_bus_error *ret_error);
int sd_bus_add_node_enumerator(sd_bus *bus, sd_bus_slot **slot, const char *path, sd_bus_node_enumerator_t callback, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_add_node_enumerator()</b> adds a D-Bus node enumerator for the given path prefix. The given callback is called to enumerate all the available objects with the given path prefix when required (e.g. when <b>org.freedesktop.DBus.Introspectable.Introspect</b> or <b>org.freedesktop.DBus.ObjectManager.GetManagedObjects</b> are called on a D-Bus service managed by sd-bus).</p>
<p><i>callback</i> is called with the path and userdata pointer registered with <b>sd_bus_add_node_enumerator()</b>. When called, it should store all the child object paths of the given path prefix in <i>ret_nodes</i> with a NULL terminator item. The callback should return a non-negative value on success. If an error occurs, it can either return a negative integer, set <i>ret_error</i> to a non-empty error or do both. Any errors returned by the callback are encoded as D-Bus errors and sent back to the caller. Errors in <i>ret_error</i> take priority over negative return values.</p>
<p>Note that a node enumerator callback will only ever be called for a single path prefix and hence, for normal operation, <i>prefix</i> can be ignored. Also, a node enumerator is only used to enumerate the available child objects under a given prefix. To install a handler for a set of dynamic child objects, use <b>sd_bus_add_fallback_vtable</b>(3).</p>
<p>When <b>sd_bus_add_node_enumerator()</b> succeeds, a slot is created internally. If the output parameter <i>slot</i> is <b>NULL</b>, a &quot;floating&quot; slot object is created, see <b>sd_bus_slot_set_floating</b>(3). Otherwise, a pointer to the slot object is returned. In that case, the reference to the slot object should be dropped when the node enumerator is not needed anymore, see <b>sd_bus_slot_unref</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_add_node_enumerator()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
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
<p><b>sd_bus_node_enumerator_t()</b> and <b>sd_bus_add_node_enumerator()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b>sd-bus</b>(3), <b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b>sd_bus_add_fallback_vtable</b>(3), <b>sd_bus_slot_unref</b>(3)</p>
