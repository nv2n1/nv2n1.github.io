---
title: "sd_bus_set_bus_client(3)"
name: "sd_bus_set_bus_client"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_bus_client/"
description: "sd_bus_set_server, sd_bus_is_server, sd_bus_get_bus_id, sd_bus_set_bus_client, sd_bus_is_bus_client, sd_bus_set_monitor, sd_bus_is_monitor – Configure connection mode for a bus object"
---

<p>sd_bus_set_server, sd_bus_is_server, sd_bus_get_bus_id, sd_bus_set_bus_client, sd_bus_is_bus_client, sd_bus_set_monitor, sd_bus_is_monitor – Configure connection mode for a bus object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_server(sd_bus *bus, int b, sd_id128_t id);
int sd_bus_is_server(sd_bus *bus);
int sd_bus_get_bus_id(sd_bus *bus, sd_id128_t *id);
int sd_bus_set_bus_client(sd_bus *bus, int b);
int sd_bus_is_bus_client(sd_bus *bus);
int sd_bus_set_monitor(sd_bus *bus, int b);
int sd_bus_is_monitor(sd_bus *bus);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_server()</b> configures the bus object as a server for direct D-Bus connections. <i>b</i> enables/disables the server mode. If zero, the server mode is disabled. Otherwise, the server mode is enabled. Configuring a bus object as a server is required to allow establishing direct connections between two peers without going via the D-Bus daemon. <i>id</i> must contain a 128-bit integer id for the server. If clients add a guid field to their D-Bus address string, the server id must match this guid or the D-Bus authentication handshake will fail. If no specific id is defined for the server, <b><a href="/docs/linux/man/3-sd_id128_randomize/">sd_id128_randomize</a></b>(3) can be used to generate a random id instead.</p>
<p><b>sd_bus_is_server()</b> returns whether the server mode is enabled for the given bus object.</p>
<p><b>sd_bus_get_bus_id()</b> stores the D-Bus server id configured using <b>sd_bus_set_server()</b> (for server bus objects) or received during D-Bus authentication (for client bus objects) in <i>id</i>.</p>
<p><b>sd_bus_set_bus_client()</b> configures the bus object as a D-Bus daemon client. <i>b</i> enables/disables the client mode. If zero, the client mode is disabled and the bus object should connect directly to a D-Bus server. Otherwise, the client mode is enabled and the bus object should connect to a D-Bus daemon. When connecting to an existing bus using any of the functions in the <b>sd_bus_open</b>(3) family of functions or any of the functions in the <b>sd_bus_default</b>(3) family of functions, the bus object is automatically configured as a bus client. However, when connecting to a D-Bus daemon by calling <b>sd_bus_set_address</b>(3) followed by <b>sd_bus_start</b>(3), the bus object should be manually configured as a bus client using <b>sd_bus_set_bus_client()</b>. By default, a bus object is not configured as a D-Bus daemon client.</p>
<p><b>sd_bus_is_bus_client()</b> returns whether the client mode is enabled/disabled for the given bus object.</p>
<p><b>sd_bus_set_monitor()</b> configures the bus object as a D-Bus monitor object. <i>b</i> enables/disables the monitor mode. If zero, the monitor mode is disabled. If non-zero, the monitor mode is enabled. When the monitor mode is enabled, no messages may be sent via the bus object and it may not expose any objects on the bus. To start monitoring messages, call the <b>org.freedesktop.DBus.Monitoring.BecomeMonitor</b> method of the D-Bus daemon and pass a list of matches indicating which messages to intercept. See <b>The D-Bus specification</b>[1] for more information.</p>
<p><b>sd_bus_is_monitor()</b> returns whether the monitor mode is enabled/disabled for the given bus object.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_set_server()</b>, <b>sd_bus_get_bus_id()</b>, <b>sd_bus_set_bus_client()</b> and <b>sd_bus_set_monitor()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p>
<p><b>sd_bus_is_server()</b>, <b>sd_bus_is_bus_client()</b> and <b>sd_bus_is_monitor()</b> return a positive integer when the server or client mode is enabled, respectively. Otherwise, they return zero.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The bus connection has already been started.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p><p>Added in version 246.</p> <p><b>-EINVAL</b></p>
<p>A required parameter was <b>NULL</b> or <i>b</i> was zero and <i>id</i> did not equal <b>SD_ID128_NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOTCONN</b></p>
<p>The bus is not connected.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_server()</b>, <b>sd_bus_is_server()</b>, <b>sd_bus_get_bus_id()</b>, <b>sd_bus_set_bus_client()</b>, <b>sd_bus_is_bus_client()</b>, <b>sd_bus_set_monitor()</b>, and <b>sd_bus_is_monitor()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html#bus-messages-become-monitor</p>
