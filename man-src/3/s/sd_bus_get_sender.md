---
title: "sd_bus_get_sender(3)"
name: "sd_bus_get_sender"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_sender/"
description: "sd_bus_set_sender, sd_bus_get_sender – Configure default sender for outgoing messages"
---

<p>sd_bus_set_sender, sd_bus_get_sender – Configure default sender for outgoing messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_sender(sd_bus *bus, const char* name);
int sd_bus_get_sender(sd_bus *bus, const char** name);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_sender()</b> configures the default sender service name to use for outgoing messages. The service name specified in the <i>name</i> parameter is set on all outgoing messages that are sent on the connection and have no sender set yet, for example through <b>sd_bus_message_set_sender</b>(3). Note that this function is only supported on direct connections, i.e. not on connections to a bus broker as the broker will fill in the sender service name automatically anyway. By default, no sender name is configured, and hence messages are sent without sender field set. If the <i>name</i> parameter is specified as <b>NULL</b> the default sender service name is cleared, returning to the default state if a default sender service name was set before. If passed as non-<b>NULL</b> the specified name must be a valid unique or well-known service name.</p>
<p><b>sd_bus_get_sender()</b> may be used to query the current default service name for outgoing messages.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p>
<p><b>-EPERM</b></p>
<p>The specified bus connection object is a not a direct but a brokered connection.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_sender()</b> and <b>sd_bus_get_sender()</b> were added in version 237.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_set_sender</b>(3)</p>
