---
title: "sd_bus_get_current_userdata(3)"
name: "sd_bus_get_current_userdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_current_userdata/"
description: "sd_bus_get_current_handler, sd_bus_get_current_message, sd_bus_get_current_slot, sd_bus_get_current_userdata – Query information of the callback a bus object is currently running"
---

<p>sd_bus_get_current_handler, sd_bus_get_current_message, sd_bus_get_current_slot, sd_bus_get_current_userdata – Query information of the callback a bus object is currently running</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
typedef int (*sd_bus_message_handler_t)(sd_bus_message *m, void *userdata, sd_bus_error *ret_error);
sd_bus_message_handler_t sd_bus_get_current_handler(sd_bus *bus);
sd_bus_message* sd_bus_get_current_message(sd_bus *bus);
sd_bus_slot* sd_bus_get_current_slot(sd_bus *bus);
void* sd_bus_get_current_userdata(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p>Whenever sd-bus is about to invoke a user-supplied callback function, it stores the current callback, D-Bus message, slot and userdata pointer and allows these to be queried via <b>sd_bus_get_current_handler()</b>, <b>sd_bus_get_current_message()</b>, <b>sd_bus_get_current_slot()</b> and <b>sd_bus_get_current_userdata()</b>, respectively. If <i>bus</i> cannot be resolved or if execution does not reside in a user-supplied callback of <i>bus</i>, these functions return <b>NULL</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the requested object. On failure, they return <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_get_current_handler()</b>, <b>sd_bus_get_current_message()</b>, <b>sd_bus_get_current_slot()</b>, and <b>sd_bus_get_current_userdata()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p>
