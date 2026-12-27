---
title: "sd_bus_detach_event(3)"
name: "sd_bus_detach_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_detach_event/"
description: "sd_bus_attach_event, sd_bus_detach_event, sd_bus_get_event – Attach a bus connection object to an event loop"
---

<p>sd_bus_attach_event, sd_bus_detach_event, sd_bus_get_event – Attach a bus connection object to an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_attach_event(sd_bus *bus, sd_event *e, int priority);
int sd_bus_detach_event(sd_bus *bus);
sd_event *sd_bus_get_event(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_attach_event()</b> attaches the specified bus connection object to an <b>sd-event</b>(3) event loop object at the specified priority (see <b>sd_event_source_set_priority</b>(3) for details on event loop priorities). When a bus connection object is attached to an event loop incoming messages will be automatically read and processed, and outgoing messages written, whenever the event loop is run. When the event loop is about to terminate, the bus connection is automatically flushed and closed (see <b>sd_bus_set_close_on_exit</b>(3) for details on this). By default, bus connection objects are not attached to any event loop. When a bus connection object is attached to one it is not necessary to invoke <b>sd_bus_wait</b>(3) or <b>sd_bus_process</b>(3) as this functionality is handled automatically by the event loop.</p>
<p><b>sd_bus_detach_event()</b> detaches a bus object from its event loop.</p>
<p>The <b>sd_bus_get_event()</b> returns the event loop object the specified bus object is currently attached to, or <b>NULL</b> if it is currently not attached to any.</p>
<p>Note that <b>sd_bus_attach_event()</b> is only one of three supported ways to implement I/O event handling for bus connections. Alternatively use <b>sd_bus_get_fd</b>(3) for hooking up a bus connection object with external or manual event loops. Or use <b>sd_bus_wait</b>(3) as a simple synchronous, blocking I/O waiting call.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_attach_event()</b> and <b>sd_bus_detach_event()</b> return 0 or a positive integer. On failure, they return a negative errno-style error code.</p>
<p><b>sd_bus_get_event()</b> returns an event loop object or <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_attach_event()</b>, <b>sd_bus_detach_event()</b>, and <b>sd_bus_get_event()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd-event</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_bus_set_close_on_exit</b>(3), <b>sd_bus_wait</b>(3), <b>sd_bus_get_fd</b>(3)</p>
