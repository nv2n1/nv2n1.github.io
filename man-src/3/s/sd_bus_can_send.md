---
title: "sd_bus_can_send(3)"
name: "sd_bus_can_send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_can_send/"
description: "sd_bus_can_send – Check which types can be sent over a bus object"
---

<p>sd_bus_can_send – Check which types can be sent over a bus object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_can_send(sd_bus *bus, char type);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_can_send()</b> is mostly used for checking if file descriptor passing is available on the given bus. <i>type</i> can be any of the <b>SD_BUS_TYPE</b> constants.</p> <h2>RETURN VALUE</h2>
<p>On failure, <b>sd_bus_can_send()</b> returns a negative errno-style error code. If values of the given type can be sent over the given bus, it returns a positive integer. Otherwise, it returns zero.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOPKG</b></p>
<p>The bus object <i>bus</i> could not be resolved.</p>
<p><b>-ENOTCONN</b></p>
<p>The input parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p>
<p><b>-ECHILD</b></p>
<p>The bus object <i>bus</i> was created in a different process.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_can_send()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p>
