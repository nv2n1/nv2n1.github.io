---
title: "sd_bus_emit_interfaces_removed_strv(3)"
name: "sd_bus_emit_interfaces_removed_strv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_emit_interfaces_removed_strv/"
description: "sd_bus_emit_signal, sd_bus_emit_signalv, sd_bus_emit_signal_to, sd_bus_emit_signal_tov, sd_bus_emit_interfaces_added, sd_bus_emit_interfaces_added_strv, sd_bus_emit_interfaces_removed, sd_bus_emit_interfaces_removed_strv, sd_bus_emit_properties_changed, sd_bus_emit_properties_changed_strv, sd_bus_emit_object_added, sd_bus_emit_object_removed – Convenience functions for emitting (standard) D-Bus signals"
---

<p>sd_bus_emit_signal, sd_bus_emit_signalv, sd_bus_emit_signal_to, sd_bus_emit_signal_tov, sd_bus_emit_interfaces_added, sd_bus_emit_interfaces_added_strv, sd_bus_emit_interfaces_removed, sd_bus_emit_interfaces_removed_strv, sd_bus_emit_properties_changed, sd_bus_emit_properties_changed_strv, sd_bus_emit_object_added, sd_bus_emit_object_removed - Convenience functions for emitting (standard) D-Bus signals</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus-vtable.h&gt;
int sd_bus_emit_signal(sd_bus *bus, const char *path, const char *interface, const char *member, const char *types, ...);
int sd_bus_emit_signalv(sd_bus *bus, const char *path, const char *interface, const char *member, const char *types, va_list ap);
int sd_bus_emit_signal_to(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, const char *types, ...);
int sd_bus_emit_signal_tov(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, const char *types, va_list ap);
int sd_bus_emit_interfaces_added(sd_bus *bus, const char *path, const char *interface, ...);
int sd_bus_emit_interfaces_added_strv(sd_bus *bus, const char *path, char **interfaces);
int sd_bus_emit_interfaces_removed(sd_bus *bus, const char *path, const char *interface, ...);
int sd_bus_emit_interfaces_removed_strv(sd_bus *bus, const char *path, char **interfaces);
int sd_bus_emit_properties_changed(sd_bus *bus, const char *path, const char *interface, const char *name, ...);
int sd_bus_emit_properties_changed_strv(sd_bus *bus, const char *path, const char *interface, char **names);
int sd_bus_emit_object_added(sd_bus *bus, const char *path);
int sd_bus_emit_object_removed(sd_bus *bus, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_emit_signal()</b> is a convenience function for initializing a bus message object and emitting the corresponding D-Bus signal. It combines the <b>sd_bus_message_new_signal</b>(3), <b>sd_bus_message_append</b>(3) and <b>sd_bus_send</b>(3) functions into a single function call. <b>sd_bus_emit_signalv()</b> is equivalent to <b>sd_bus_message_append()</b>, except that it is called with a &quot;va_list&quot; instead of a variable number of arguments.</p>
<p><b>sd_bus_emit_signal_to()</b> and <b>sd_bus_emit_signal_tov()</b> are identical to <b>sd_bus_emit_signal()</b> and <b>sd_bus_emit_signalv()</b>, except that they can emit the signal to a single destination. Give <i>destination</i> as <b>NULL</b> to broadcast the signal.</p>
<p><b>sd_bus_emit_interfaces_added()</b> and <b>sd_bus_emit_interfaces_removed()</b> are used to implement the <b>InterfacesAdded</b> and <b>InterfacesRemoved</b> signals of the <b>org.freedesktop.DBus.ObjectManager</b> interface. They take a path whose interfaces have been modified as an argument and a variable list of interfaces that have been added or removed, respectively. The final argument passed to <b>sd_bus_emit_interfaces_added()</b> and <b>sd_bus_emit_interfaces_removed()</b> <i>must</i> be <b>NULL</b>. This allows both functions to safely determine the number of passed interface arguments. <b>sd_bus_emit_interfaces_added_strv()</b> and <b>sd_bus_emit_interfaces_removed_strv()</b> are identical to their respective counterparts but both take the list of interfaces as a single argument instead of a variable number of arguments.</p>
<p><b>sd_bus_emit_properties_changed()</b> is used to implement the <b>PropertiesChanged</b> signal of the <b>org.freedesktop.DBus.Properties</b> interface. It takes an object path, interface and a variable list of property names as its arguments. The final argument passed to <b>sd_bus_emit_properties_changed()</b> <i>must</i> be <b>NULL</b>. This allows it to safely determine the number of passed property names. <b>sd_bus_emit_properties_changed_strv()</b> is identical to <b>sd_bus_emit_properties_changed()</b> but takes the list of property names as a single argument instead of a variable number of arguments.</p>
<p><b>sd_bus_emit_object_added()</b> and <b>sd_bus_emit_object_removed()</b> are convenience functions for emitting the <b>InterfacesAdded</b> or <b>InterfacesRemoved</b> signals for all interfaces registered on a specific object path, respectively. This includes any parent fallback vtables if they are not overridden by a more applicable child vtable. It also includes all the standard D-Bus interfaces implemented by sd-bus itself on any registered object.</p>
<p>Note that <b>sd_bus_emit_interfaces_added()</b>, <b>sd_bus_emit_interfaces_removed()</b>, <b>sd_bus_emit_object_added()</b> and <b>sd_bus_emit_object_removed()</b> require an object manager to have been registered on the given object path or one of its parent object paths using <b>sd_bus_add_object_manager</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>One of the required parameters is <b>NULL</b> or invalid. A reserved D-Bus interface was passed as the <i>interface</i> parameter.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-ESRCH</b></p>
<p>One of <b>sd_bus_emit_interfaces_added()</b>, <b>sd_bus_emit_interfaces_removed()</b>, <b>sd_bus_emit_object_added()</b> or <b>sd_bus_emit_object_removed()</b> was called on an object without an object manager registered on its own object path or one of its parent object paths.</p>
<p>See the man pages of <b>sd_bus_message_new_signal</b>(3), <b>sd_bus_message_append</b>(3) and <b>sd_bus_send</b>(3) for more possible errors.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_emit_signal()</b>, <b>sd_bus_emit_interfaces_added()</b>, <b>sd_bus_emit_interfaces_added_strv()</b>, <b>sd_bus_emit_interfaces_removed()</b>, <b>sd_bus_emit_interfaces_removed_strv()</b>, <b>sd_bus_emit_properties_changed()</b>, <b>sd_bus_emit_properties_changed_strv()</b>, were added in version 221.</p>
<p><b>sd_bus_emit_object_added()</b>, and <b>sd_bus_emit_object_removed()</b> were added in version 222.</p>
<p><b>sd_bus_emit_signalv()</b> was added in version 246.</p>
<p><b>sd_bus_emit_signal_to()</b> and <b>sd_bus_emit_signal_tov()</b> were added in version 253.</p> <h2>SEE ALSO</h2>
<p><b>sd-bus</b>(3), <b><a href="/docs/linux/man/1-busctl/">busctl</a></b>(1), <b>sd_bus_message_new_signal</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_send</b>(3), <b>sd_bus_call_method</b>(3)</p>
