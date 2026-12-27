---
title: "sd_bus_get_name_machine_id(3)"
name: "sd_bus_get_name_machine_id"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_name_machine_id/"
description: "sd_bus_get_name_machine_id – Retrieve a bus client's machine identity"
---

<p>sd_bus_get_name_machine_id – Retrieve a bus client's machine identity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_get_name_machine_id(sd_bus *bus, const char *name, sd_id128_t *machine);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_get_name_machine_id()</b> retrieves the D-Bus machine identity of the machine that the bus client identified by <i>name</i> is running on. Internally, it calls the <b>GetMachineId</b> method of the <b>org.freedesktop.DBus.Peer</b> interface. The D-Bus machine identity is a 128-bit UUID. On Linux systems running systemd, this corresponds to the contents of /etc/machine-id. On success, the machine identity is stored in <i>machine</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_get_name_machine_id()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p>
