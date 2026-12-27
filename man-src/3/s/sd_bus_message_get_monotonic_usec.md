---
title: "sd_bus_message_get_monotonic_usec(3)"
name: "sd_bus_message_get_monotonic_usec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_get_monotonic_usec/"
description: "sd_bus_message_get_monotonic_usec, sd_bus_message_get_realtime_usec, sd_bus_message_get_seqnum – Retrieve the sender timestamps and sequence number of a message"
---

<p>sd_bus_message_get_monotonic_usec, sd_bus_message_get_realtime_usec, sd_bus_message_get_seqnum – Retrieve the sender timestamps and sequence number of a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_get_monotonic_usec(sd_bus_message *message, uint64_t *usec);
int sd_bus_message_get_realtime_usec(sd_bus_message *message, uint64_t *usec);
int sd_bus_message_get_seqnum(sd_bus_message *message, uint64_t *seqnum);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_get_monotonic_usec()</b> returns the monotonic timestamp of the time the message was sent. This value is in microseconds since the <b>CLOCK_MONOTONIC</b> epoch, see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for details.</p>
<p>Similarly, <b>sd_bus_message_get_realtime_usec()</b> returns the realtime (wallclock) timestamp of the time the message was sent. This value is in microseconds since Jan 1st, 1970, i.e. in the <b>CLOCK_REALTIME</b> clock.</p>
<p><b>sd_bus_message_get_seqnum()</b> returns the kernel-assigned sequence number of the message. The kernel assigns a global, monotonically increasing sequence number to all messages transmitted on the local system, at the time the message was sent. This sequence number is useful for determining message send order, even across different buses of the local system. The sequence number combined with the boot ID of the system (as returned by <b><a href="/docs/linux/man/3-sd_id128_get_boot/">sd_id128_get_boot</a></b>(3)) is a suitable globally unique identifier for bus messages.</p>
<p>Note that the sending order and receiving order of messages might differ, in particular for broadcast messages. This means that the sequence number and the timestamps of messages a client reads are not necessarily monotonically increasing.</p>
<p>These timestamps and the sequence number are attached to each message by the kernel and cannot be manipulated by the sender.</p>
<p>Note that these timestamps are only available on some bus transports, and only after support for them has been negotiated with the <b>sd_bus_negotiate_timestamp</b>(3) call.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, these calls return a negative errno-style error code.</p>
<p>On success, the timestamp or sequence number is returned in the specified 64-bit unsigned integer variable.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>A specified parameter is invalid.</p>
<p><b>-ENODATA</b></p>
<p>No timestamp or sequence number information is attached to the passed message. This error is returned if the underlying transport does not support timestamping or assigning of sequence numbers, or if this feature has not been negotiated with <b>sd_bus_negotiate_timestamp</b>(3).</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_get_monotonic_usec()</b>, <b>sd_bus_message_get_realtime_usec()</b>, and <b>sd_bus_message_get_seqnum()</b> were added in version 209.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_negotiate_timestamp</b>(3), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/3-sd_id128_get_boot/">sd_id128_get_boot</a></b>(3)</p>
