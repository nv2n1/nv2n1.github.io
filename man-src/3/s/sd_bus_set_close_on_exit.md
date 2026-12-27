---
title: "sd_bus_set_close_on_exit(3)"
name: "sd_bus_set_close_on_exit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_close_on_exit/"
description: "sd_bus_set_close_on_exit, sd_bus_get_close_on_exit – Control whether to close the bus connection during the event loop exit phase"
---

<p>sd_bus_set_close_on_exit, sd_bus_get_close_on_exit – Control whether to close the bus connection during the event loop exit phase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_close_on_exit(sd_bus *bus, int b);
int sd_bus_get_close_on_exit(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_close_on_exit()</b> may be used to enable or disable whether the bus connection is automatically flushed (as in <b>sd_bus_flush</b>(3)) and closed (as in <b>sd_bus_close</b>(3)) during the exit phase of the event loop. This logic only applies to bus connections that are attached to an <b>sd-event</b>(3) event loop, see <b>sd_bus_attach_event</b>(3). By default, this mechanism is enabled and makes sure that any pending messages that have not been written to the bus connection are written out when the event loop is shutting down. In some cases this behaviour is not desirable, for example when the bus connection shall remain usable until after the event loop exited. If <i>b</i> is true, the feature is enabled (which is the default), otherwise disabled.</p>
<p><b>sd_bus_get_close_on_exit()</b> may be used to query the current setting of this feature. It returns zero when the feature is disabled, and positive if enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_set_close_on_exit()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p>
<p><b>sd_bus_get_close_on_exit()</b> returns 0 if the feature is currently disabled or a positive integer if it is enabled. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection was created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_close_on_exit()</b> and <b>sd_bus_get_close_on_exit()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_flush</b>(3), <b>sd_bus_attach_event</b>(3), <b>sd-event</b>(3), <b>sd_event_add_exit</b>(3)</p>
