---
title: "sd_bus_negotiate_timestamp(3)"
name: "sd_bus_negotiate_timestamp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_negotiate_timestamp/"
description: "sd_bus_negotiate_fds, sd_bus_negotiate_timestamp, sd_bus_negotiate_creds, sd_bus_get_creds_mask – Control feature negotiation on bus connections"
---

<p>sd_bus_negotiate_fds, sd_bus_negotiate_timestamp, sd_bus_negotiate_creds, sd_bus_get_creds_mask – Control feature negotiation on bus connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_negotiate_fds(sd_bus *bus, int b);
int sd_bus_negotiate_timestamp(sd_bus *bus, int b);
int sd_bus_negotiate_creds(sd_bus *bus, int b, uint64_t mask);
int sd_bus_get_creds_mask(sd_bus *bus, uint64_t *mask);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_negotiate_fds()</b> controls whether file descriptor passing shall be negotiated for the specified bus connection. It takes a bus object and a boolean, which, when true, enables file descriptor passing, and, when false, disables it. Note that not all transports and servers support file descriptor passing. In particular, networked transports generally do not support file descriptor passing. To find out whether file descriptor passing is available after negotiation, use <b>sd_bus_can_send</b>(3) and pass <b>SD_BUS_TYPE_UNIX_FD</b>. Note that file descriptor passing is always enabled for both sending and receiving or for neither, but never only in one direction. By default, file descriptor passing is negotiated for all connections.</p>
<p><b>sd_bus_negotiate_timestamp()</b> controls whether implicit sender timestamps shall be attached automatically to all incoming messages. Takes a bus object and a boolean, which, when true, enables timestamping, and, when false, disables it. Use <b>sd_bus_message_get_monotonic_usec</b>(3), <b>sd_bus_message_get_realtime_usec</b>(3), <b>sd_bus_message_get_seqnum</b>(3) to query the timestamps of incoming messages. If negotiation is disabled or not supported, these calls will fail with <b>-ENODATA</b>. Note that currently no transports support timestamping of messages. By default, message timestamping is not negotiated for connections.</p>
<p><b>sd_bus_negotiate_creds()</b> controls whether and which implicit sender credentials shall be attached automatically to all incoming messages. Takes a bus object and a boolean indicating whether to enable or disable the credential parts encoded in the bit mask value argument. Note that not all transports support attaching sender credentials to messages, or do not support all types of sender credential parameters, or might suppress them under certain circumstances for individual messages. Specifically, dbus1 only supports <b>SD_BUS_CREDS_UNIQUE_NAME</b>. The sender credentials are suitable for authorization decisions. By default, only <b>SD_BUS_CREDS_WELL_KNOWN_NAMES</b> and <b>SD_BUS_CREDS_UNIQUE_NAME</b> are enabled. In fact, these two credential fields are always sent along and cannot be turned off.</p>
<p><b>sd_bus_get_creds_mask()</b> returns the set of sender credentials that was negotiated to be attached to all incoming messages in <i>mask</i>. This value is an upper boundary only. Hence, always make sure to explicitly check which credentials are attached to a specific message before using it.</p>
<p>The <b>sd_bus_negotiate_fds()</b> function may be called only before the connection has been started with <b>sd_bus_start</b>(3). Both <b>sd_bus_negotiate_timestamp()</b> and <b>sd_bus_negotiate_creds()</b> may also be called after a connection has been set up. Note that, when operating on a connection that is shared between multiple components of the same program (for example via <b>sd_bus_default</b>(3)), it is highly recommended to only enable additional per message metadata fields, but never disable them again, in order not to disable functionality needed by other components.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EPERM</b></p>
<p>The bus connection has already been started.</p>
<p><b>-EINVAL</b></p>
<p>An argument is invalid.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus was created in a different process, library or module instance.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_negotiate_fds()</b>, <b>sd_bus_negotiate_timestamp()</b>, and <b>sd_bus_negotiate_creds()</b> were added in version 212.</p>
<p><b>sd_bus_get_creds_mask()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_start</b>(3), <b>sd_bus_can_send</b>(3), <b>sd_bus_message_get_monotonic_usec</b>(3), <b>sd_bus_message_get_realtime_usec</b>(3), <b>sd_bus_message_get_seqnum</b>(3), <b>sd_bus_message_get_creds</b>(3)</p>
