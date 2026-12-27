---
title: "sd_bus_set_connected_signal(3)"
name: "sd_bus_set_connected_signal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_connected_signal/"
description: "sd_bus_set_connected_signal, sd_bus_get_connected_signal – Control emission of local connection establishment signal on bus connections"
---

<p>sd_bus_set_connected_signal, sd_bus_get_connected_signal – Control emission of local connection establishment signal on bus connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_connected_signal(sd_bus *bus, int b);
int sd_bus_get_connected_signal(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_connected_signal()</b> may be used to control whether a local, synthetic <b>Connected()</b> signal message shall be generated and enqueued for dispatching when the connection is fully established. If the <i>b</i> parameter is zero the message is not generated (the default), otherwise it is generated.</p>
<p><b>sd_bus_get_connected_signal()</b> may be used to query whether this feature is enabled. It returns zero if not, positive otherwise.</p>
<p>The <b>Connected()</b> signal message is generated from the &quot;org.freedesktop.DBus.Local&quot; service and interface, and &quot;/org/freedesktop/DBus/Local&quot; object path. Use <b>sd_bus_match_signal_async</b>(3) to match on this signal.</p>
<p>This message is particularly useful on slow transports where connections take a long time to be established. This is especially the case when <b>sd_bus_set_watch_bind</b>(3) is used. The signal is generated when the <b>sd_bus_is_ready</b>(3) returns positive for the first time.</p>
<p>The <b>Connected()</b> signal corresponds with the <b>Disconnected()</b> signal that is synthesized locally when the connection is terminated. The latter is generated unconditionally however, unlike the former which needs to be enabled explicitly before it is generated, with <b>sd_bus_set_connected_signal()</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_connected_signal()</b> and <b>sd_bus_get_connected_signal()</b> were added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_match_signal_async</b>(3), <b>sd_bus_set_watch_bind</b>(3), <b>sd_bus_is_ready</b>(3)</p>
