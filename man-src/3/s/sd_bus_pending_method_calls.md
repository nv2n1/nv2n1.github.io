---
title: "sd_bus_pending_method_calls(3)"
name: "sd_bus_pending_method_calls"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_pending_method_calls/"
description: "sd_bus_pending_method_calls – Return the number of currently pending, outgoing method calls"
---

<p>sd_bus_pending_method_calls – Return the number of currently pending, outgoing method calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_pending_method_calls(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_pending_method_calls()</b> returns the number of currently pending outgoing method calls, i.e. method calls enqueued with <b>sd_bus_call_async</b>(3) for which no reply has been received yet, and which have not reached a timeout yet.</p>
<p>The <i>bus</i> argument may be <b>NULL</b>, in which case zero is returned.</p> <h2>RETURN VALUE</h2>
<p>This function returns 0 if there are no pending method calls, or a <b>NULL</b> bus object was specified. On failure, a negative errno-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_pending_method_calls()</b> was added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call_async</b>(3)</p>
