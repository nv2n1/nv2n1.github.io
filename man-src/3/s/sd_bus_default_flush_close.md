---
title: "sd_bus_default_flush_close(3)"
name: "sd_bus_default_flush_close"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_default_flush_close/"
description: "sd_bus_close, sd_bus_flush, sd_bus_default_flush_close – Close and flush a bus connection"
---

<p>sd_bus_close, sd_bus_flush, sd_bus_default_flush_close – Close and flush a bus connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
void sd_bus_close(sd_bus *bus);
int sd_bus_flush(sd_bus *bus);
void sd_bus_default_flush_close(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_close()</b> disconnects the specified bus connection. When this call is invoked and the specified bus object refers to an active connection it is immediately terminated. No further messages may be sent or received on it. Any messages queued in the bus object (both incoming and outgoing) are released. If invoked on <b>NULL</b> bus object or when the bus connection is already closed this function executes no operation. This call does not free or unreference the bus object itself. Use <b>sd_bus_unref</b>(3) for that.</p>
<p><b>sd_bus_flush()</b> synchronously writes out all outgoing queued message on a bus connection if there are any. This function call may block if the peer is not processing bus messages quickly.</p>
<p>Before a program exits it is usually a good idea to flush any pending messages with <b>sd_bus_flush()</b> and then close connections with <b>sd_bus_close()</b> to ensure that no unwritten messages are lost, no further messages may be queued and all incoming but unprocessed messages are released. After both operations have been done, it is a good idea to also drop any remaining references to the bus object so that it may be freed. Since these three operations are frequently done together a helper call <b>sd_bus_flush_close_unref</b>(3) is provided that combines them into one.</p>
<p><b>sd_bus_default_flush_close()</b> is similar to <b>sd_bus_flush_close_unref()</b>, but does not take a bus pointer argument and instead iterates over any of the &quot;default&quot; buses opened by <b>sd_bus_default</b>(3), <b>sd_bus_default_user</b>(3), <b>sd_bus_default_system</b>(3), and similar calls. <b>sd_bus_default_flush_close()</b> is particularly useful to clean up any buses opened using those calls before the program exits.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_flush()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_close()</b> and <b>sd_bus_flush()</b> were added in version 221.</p>
<p><b>sd_bus_default_flush_close()</b> was added in version 227.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_unref</b>(3), <b>sd_bus_set_close_on_exit</b>(3)</p>
