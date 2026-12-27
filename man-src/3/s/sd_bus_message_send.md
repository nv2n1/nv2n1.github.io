---
title: "sd_bus_message_send(3)"
name: "sd_bus_message_send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_send/"
description: "sd_bus_send, sd_bus_send_to, sd_bus_message_send – Queue a D-Bus message for transfer"
---

<p>sd_bus_send, sd_bus_send_to, sd_bus_message_send – Queue a D-Bus message for transfer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_send(sd_bus *bus, sd_bus_message *m, uint64_t *cookie);
int sd_bus_send_to(sd_bus *bus, sd_bus_message *m, const char *destination, uint64_t *cookie);
int sd_bus_message_send(sd_bus_message *m);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_send()</b> queues the bus message object <i>m</i> for transfer. If <i>bus</i> is <b>NULL</b>, the bus that <i>m</i> is attached to is used. <i>bus</i> only needs to be set when the message is sent to a different bus than the one it is attached to, for example when forwarding messages. If the output parameter <i>cookie</i> is not <b>NULL</b>, it is set to the message identifier. This value can later be used to match incoming replies to their corresponding messages. If <i>cookie</i> is set to <b>NULL</b> and the message is not sealed, <b>sd_bus_send()</b> assumes the message <i>m</i> does not expect a reply and adds the necessary headers to indicate this.</p>
<p>Note that in most scenarios, <b>sd_bus_send()</b> should not be called directly. Instead, use higher level functions such as <b>sd_bus_call_method</b>(3) and <b>sd_bus_reply_method_return</b>(3) which call <b>sd_bus_send()</b> internally.</p>
<p><b>sd_bus_send_to()</b> is a shorthand for sending a message to a specific destination. It's main use case is to simplify sending unicast signal messages (signals that only have a single receiver). It's behavior is similar to calling <b>sd_bus_message_set_destination</b>(3) followed by calling <b>sd_bus_send()</b>.</p>
<p><b>sd_bus_send()</b>/<b>sd_bus_send_to()</b> will write the message directly to the underlying transport (e.g. kernel socket buffer) if possible. If the connection is not set up fully yet the message is queued locally. If the transport buffers are congested any unwritten message data is queued locally, too. If the connection has been closed or is currently being closed the call fails. <b>sd_bus_process</b>(3) should be invoked to write out any queued message data to the transport.</p>
<p><b>sd_bus_message_send()</b> is the same as <b>sd_bus_send()</b> but without the first and last argument. <b>sd_bus_message_send(m)</b> is equivalent to <b>sd_bus_send(sd_bus_message_get_bus(m), m, NULL)</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The input parameter <i>m</i> is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-EOPNOTSUPP</b></p>
<p>The bus connection does not support sending file descriptors.</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p><p>Added in version 246.</p> <p><b>-ENOBUFS</b></p>
<p>The bus connection's write queue is full.</p><p>Added in version 246.</p> <p><b>-ENOTCONN</b></p>
<p>The input parameter <i>bus</i> is <b>NULL</b> or the bus is not connected.</p><p>Added in version 246.</p> <p><b>-ECONNRESET</b></p>
<p>The bus connection was closed while waiting for the response.</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_send()</b> and <b>sd_bus_send_to()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call_method</b>(3), <b>sd_bus_message_set_destination</b>(3), <b>sd_bus_reply_method_return</b>(3), <b>sd_bus_process</b>(3)</p>
