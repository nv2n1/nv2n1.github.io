---
title: "sd_bus_list_names(3)"
name: "sd_bus_list_names"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_list_names/"
description: "sd_bus_list_names – Retrieve information about registered names on a bus"
---

<p>sd_bus_list_names – Retrieve information about registered names on a bus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_list_names(sd_bus *bus, char ***acquired, char ***activatable);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_list_names()</b> retrieves information about the registered names on a bus. If <i>acquired</i> is not <b>NULL</b>, this function calls <b>org.freedesktop.DBus.ListNames</b>[1] to retrieve the list of currently-owned names on the bus. If <i>acquired</i> is not <b>NULL</b>, the function calls <b>org.freedesktop.DBus.ListActivableNames</b>[2] to retrieve the list of all names on the bus that can be activated. Note that ownership of the arrays returned by <b>sd_bus_list_names()</b> in <i>acquired</i> and <i>activatable</i> is transferred to the caller and hence, the caller is responsible for freeing these arrays and their contents.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_list_names()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>bus</i> or both <i>acquired</i> and <i>activatable</i> were <b>NULL</b>.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p>
<p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus is not connected.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_list_names()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>org.freedesktop.DBus.ListNames</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#bus-messages-list-names</p>
<dl> 
<dt> 2.</dt> 
<dd>org.freedesktop.DBus.ListActivableNames</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#bus-messages-list-activatable-names</p>
