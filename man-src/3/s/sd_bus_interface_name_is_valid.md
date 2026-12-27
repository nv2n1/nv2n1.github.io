---
title: "sd_bus_interface_name_is_valid(3)"
name: "sd_bus_interface_name_is_valid"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_interface_name_is_valid/"
description: "sd_bus_interface_name_is_valid, sd_bus_service_name_is_valid, sd_bus_member_name_is_valid, sd_bus_object_path_is_valid – Check if a string is a valid bus name or object path"
---

<p>sd_bus_interface_name_is_valid, sd_bus_service_name_is_valid, sd_bus_member_name_is_valid, sd_bus_object_path_is_valid – Check if a string is a valid bus name or object path</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_interface_name_is_valid(const char* p);
int sd_bus_service_name_is_valid(const char* p);
int sd_bus_member_name_is_valid(const char* p);
int sd_bus_object_path_is_valid(const char* p);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_interface_name_is_valid()</b> checks if a given string <i>p</i> is a syntactically valid bus interface name. Similarly, <b>sd_bus_service_name_is_valid()</b> checks if the argument is a valid bus service name, <b>sd_bus_member_name_is_valid()</b> checks if the argument is a valid bus interface member name, and <b>sd_bus_object_path_is_valid()</b> checks if the argument is a valid bus object path. Those functions generally check that only allowed characters are used and that the length of the string is within limits.</p> <h2>RETURN VALUE</h2>
<p>Those functions return 1 if the argument is a valid interface / service / member name or object path, and 0 if it is not. If the argument is <b>NULL</b>, an error is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>p</i> parameter is <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_interface_name_is_valid()</b>, <b>sd_bus_service_name_is_valid()</b>, <b>sd_bus_member_name_is_valid()</b>, and <b>sd_bus_object_path_is_valid()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call_method</b>(3)</p>
