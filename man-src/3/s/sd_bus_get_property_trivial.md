---
title: "sd_bus_get_property_trivial(3)"
name: "sd_bus_get_property_trivial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_property_trivial/"
description: "sd_bus_set_property, sd_bus_set_propertyv, sd_bus_get_property, sd_bus_get_property_trivial, sd_bus_get_property_string, sd_bus_get_property_strv – Set or query D-Bus service properties"
---

<p>sd_bus_set_property, sd_bus_set_propertyv, sd_bus_get_property, sd_bus_get_property_trivial, sd_bus_get_property_string, sd_bus_get_property_strv – Set or query D-Bus service properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_property(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, const char *type, ...);
int sd_bus_set_propertyv(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, const char *type, va_list ap);
int sd_bus_get_property(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, sd_bus_message **reply, const char *type);
int sd_bus_get_property_trivial(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, char type, void *ret_ptr);
int sd_bus_get_property_string(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, char **ret);
int sd_bus_get_property_strv(sd_bus *bus, const char *destination, const char *path, const char *interface, const char *member, sd_bus_error *ret_error, char ***ret);</code></pre><h2>DESCRIPTION</h2>
<p>These functions set or query D-Bus properties. D-Bus properties are service fields exposed via the <b>org.freedesktop.DBus.Properties</b> interface. Under the hood, these functions call methods of the <b>org.freedesktop.DBus.Properties</b> interface and as a result their semantics are similar to <b>sd_bus_call_method</b>(3).</p>
<p><b>sd_bus_set_property()</b> sets a D-Bus property. If setting the property fails or an internal error occurs, an error is returned and an extended description of the error is optionally stored in <i>ret_error</i> if it is not <b>NULL</b>. <i>type</i> and the arguments that follow it describe the new value of the property and must follow the format described in <b>sd_bus_message_append</b>(3).</p>
<p><b>sd_bus_set_propertyv()</b> is equivalent to <b>sd_bus_set_property()</b>, except that it is called with a &quot;va_list&quot; instead of a variable number of arguments.</p>
<p><b>sd_bus_get_property()</b> queries a D-Bus property. If retrieving the property fails or an internal error occurs, an error is returned and an extended description of the error is optionally stored in <i>ret_error</i> if it is not <b>NULL</b>. On success, the property is stored in <i>reply</i>. <i>type</i> describes the property type and must follow the format described in <b>sd_bus_message_append</b>(3).</p>
<p><b>sd_bus_get_property_trivial()</b>, <b>sd_bus_get_property_string()</b> and <b>sd_bus_get_property_strv()</b> are shorthands for <b>sd_bus_get_property()</b> that are used to query basic, string and string vector properties respectively. The caller is responsible for freeing the string and string vector results stored in <i>ret</i> by <b>sd_bus_get_property_string()</b> and <b>sd_bus_get_property_strv()</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>See the <b>sd_bus_call_method</b>(3) man page for a list of possible errors.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_property()</b>, <b>sd_bus_set_propertyv()</b>, <b>sd_bus_get_property()</b>, <b>sd_bus_get_property_trivial()</b>, <b>sd_bus_get_property_string()</b>, and <b>sd_bus_get_property_strv()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call_method</b>(3)</p>
