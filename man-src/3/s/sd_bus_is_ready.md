---
title: "sd_bus_is_ready(3)"
name: "sd_bus_is_ready"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_is_ready/"
description: "sd_bus_is_open, sd_bus_is_ready – Check whether the bus connection is open or ready"
---

<p>sd_bus_is_open, sd_bus_is_ready – Check whether the bus connection is open or ready</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_is_open(sd_bus *bus);
int sd_bus_is_ready(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_is_open()</b> checks whether the specified bus connection is open, i.e. in the process of being established, already established or in the process of being torn down. It returns zero when the connection has not been started yet (i.e. <b>sd_bus_start</b>(3) or some equivalent call has not been invoked yet), or is fully terminated again (for example after <b>sd_bus_close</b>(3)), it returns positive otherwise.</p>
<p><b>sd_bus_is_ready()</b> checks whether the specified connection is fully established, i.e. completed the connection and authentication phases of the protocol and received the <b>Hello()</b> method call response, and is not in the process of being torn down again. It returns zero outside of this state, and positive otherwise. Effectively, this function returns positive while regular messages can be sent or received on the connection.</p>
<p>The <i>bus</i> argument may be <b>NULL</b>, zero is also returned in that case.</p>
<p>To be notified when the connection is fully established, use <b>sd_bus_set_connected_signal</b>(3) and install a match for the <b>Connected()</b> signal on the &quot;org.freedesktop.DBus.Local&quot; interface. To be notified when the connection is torn down again, install a match for the <b>Disconnected()</b> signal on the &quot;org.freedesktop.DBus.Local&quot; interface.</p> <h2>RETURN VALUE</h2>
<p>Those functions return 0 if the bus is <i>not</i> in the given state, and a positive integer when it is. On failure, a negative errno-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_is_open()</b> was added in version 221.</p>
<p><b>sd_bus_is_ready()</b> was added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_start</b>(3), <b>sd_bus_close</b>(3), <b>sd_bus_set_connected_signal</b>(3)</p>
