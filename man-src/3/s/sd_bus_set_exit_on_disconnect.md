---
title: "sd_bus_set_exit_on_disconnect(3)"
name: "sd_bus_set_exit_on_disconnect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_exit_on_disconnect/"
description: "sd_bus_set_exit_on_disconnect, sd_bus_get_exit_on_disconnect – Control the exit behavior when the bus object disconnects"
---

<p>sd_bus_set_exit_on_disconnect, sd_bus_get_exit_on_disconnect – Control the exit behavior when the bus object disconnects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_exit_on_disconnect(sd_bus *bus, int b);
int sd_bus_get_exit_on_disconnect(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_exit_on_disconnect()</b> may be used to configure the exit behavior when the given bus object disconnects. If <i>b</i> is zero, no special logic is executed when the bus object disconnects. If <i>b</i> is non-zero, the behavior on disconnect depends on whether the bus object is attached to an event loop or not. If the bus object is attached to an event loop (see <b>sd_bus_attach_event</b>(3)), the event loop is closed when the bus object disconnects (as if calling <b>sd_event_exit</b>(3)). Otherwise, <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3) is called. The exit code passed to <b>sd_event_exit()</b> and <b>exit()</b> is <b>EXIT_FAILURE</b>. If the bus object has already disconnected when enabling the exit behavior, the exit behavior is executed immediately. By default, the exit behavior is disabled.</p>
<p><b>sd_bus_get_exit_on_disconnect()</b> returns whether the exit on disconnect behavior is enabled for the given bus object.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_set_exit_on_disconnect()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p>
<p><b>sd_bus_get_exit_on_disconnect()</b> returns a positive integer if the exit on disconnect behavior is enabled. Otherwise, it returns zero.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>A required parameter was <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>The bus object could not be resolved.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus connection was created in a different process, library or module instance.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_exit_on_disconnect()</b> and <b>sd_bus_get_exit_on_disconnect()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_attach_event</b>(3), <b>sd-event</b>(3), <b>sd_event_exit</b>(3)</p>
