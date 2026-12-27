---
title: "sd_bus_start(3)"
name: "sd_bus_start"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_start/"
description: "sd_bus_start – Initiate a bus connection to the D-bus broker daemon"
---

<p>sd_bus_start – Initiate a bus connection to the D-bus broker daemon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_start(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_start()</b> connects an existing bus connection object to the D-Bus broker daemon, usually <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1) or <b>dbus-broker</b>(1). The mechanism to use for the connection must be configured before the call to <b>sd_bus_start()</b>, using one of <b>sd_bus_set_address</b>(3), <b>sd_bus_set_fd</b>(3), or <b>sd_bus_set_exec</b>(3). <b>sd_bus_start()</b> will open the connection socket or spawn the executable as needed, and asynchronously start a <b>org.freedesktop.DBus.Hello()</b> call. The answer to the Hello call will be processed later from <b>sd_bus_process</b>(3). If opening of the connection or queuing of the asynchronous call fail, the connection will be closed with <b>sd_bus_close</b>(3).</p>
<p>In most cases, it is better to use <b>sd_bus_default_user</b>(3), <b>sd_bus_default_system</b>(3) or related calls instead of the more low-level <b>sd_bus_new()</b> and <b>sd_bus_start()</b>. The higher-level functions not only allocate a bus object but also start the connection to a well-known bus in a single function call.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p><b>-EINVAL</b></p>
<p>The input parameter <i>bus</i> is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>Bus object <i>bus</i> could not be resolved.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The input parameter <i>bus</i> is in a wrong state (<b>sd_bus_start()</b> may only be called once on a newly-created bus object).</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus object <i>bus</i> was created in a different process.</p><p>Added in version 246.</p> <p>In addition, other connection-related errors may be returned. See <b>sd_bus_send</b>(3).</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_start()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_default</b>(3), <b>sd_bus_call_async</b>(3)</p>
