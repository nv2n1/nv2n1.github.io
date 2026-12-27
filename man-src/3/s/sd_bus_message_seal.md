---
title: "sd_bus_message_seal(3)"
name: "sd_bus_message_seal"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_seal/"
description: "sd_bus_message_seal – Prepare a D-Bus message for transmission"
---

<p>sd_bus_message_seal – Prepare a D-Bus message for transmission</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_seal(sd_bus_message *m, uint64_t cookie, uint64_t timeout_usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_seal()</b> finishes the message <i>m</i> and prepares it for transmission using <b>sd_bus_send</b>(3). <i>cookie</i> specifies the identifier used to match the message reply to its corresponding request. <i>timeout_usec</i> specifies the maximum time in microseconds to wait for a reply to arrive.</p>
<p>Note that in most scenarios, it is not necessary to call this function directly. <b>sd_bus_call</b>(3), <b>sd_bus_call_async</b>(3) and <b>sd_bus_send</b>(3) will seal any given messages if they have not been sealed yet.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>m</i> parameter is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-EBADMSG</b></p>
<p>The D-Bus message <i>m</i> has open containers.</p><p>Added in version 246.</p> <p><b>-ENOMSG</b></p>
<p>The D-Bus message <i>m</i> is a reply but its type signature does not match the return type signature of its corresponding member in the object vtable.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_seal()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_call</b>(3), <b>sd_bus_call_async</b>(3), <b>sd_bus_send</b>(3)</p>
