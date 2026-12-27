---
title: "sd_bus_process(3)"
name: "sd_bus_process"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_process/"
description: "sd_bus_process – Drive the connection"
---

<p>sd_bus_process – Drive the connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_process(sd_bus *bus, sd_bus_message **ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_process()</b> drives the connection between the client and the message bus. That is, it handles connecting, authentication, and processing of messages. When invoked, pending I/O work is executed, and queued incoming messages are dispatched to registered callbacks. Each time it is invoked a single operation is executed. It returns zero when no operations were pending and positive if a message was processed. When zero is returned the caller should poll for I/O events before calling into <b>sd_bus_process()</b> again. For that either use the simple, blocking <b>sd_bus_wait</b>(3) call, or hook up the bus connection object to an external or manual event loop using <b>sd_bus_get_fd</b>(3).</p>
<p><b>sd_bus_process()</b> processes at most one incoming message per call. If the parameter <i>ret</i> is not <b>NULL</b> and the call processed a message, <i>*ret</i> is set to this message. The caller owns a reference to this message and should call <b>sd_bus_message_unref</b>(3) when the message is no longer needed. If <i>ret</i> is not <b>NULL</b> and progress was made, but no message was processed, <i>*ret</i> is set to <b>NULL</b>. Note that only messages not already handled by the various types of registered message handlers (i.e. by filters registered via <b>sd_bus_add_filter</b>(3), object handlers registered via <b>sd_bus_add_object</b>(3), matches registered via <b>sd_bus_add_match</b>(3), and related) will be returned through this parameter. Also note that if such a message handler returns a zero return value (as opposed to some value &gt; 0) an incoming message will not be considered handled, and be passed to other suitable handlers (until one returns &gt; &gt; 0), or returned by <b>sd_bus_process()</b> (in case none returns &gt; 0).</p>
<p>If the bus object is connected to an <b>sd-event</b>(3) event loop (with <b>sd_bus_attach_event</b>(3)), it is not necessary to call <b>sd_bus_process()</b> directly as it is invoked automatically when necessary.</p> <h2>RETURN VALUE</h2>
<p>If progress was made, a positive integer is returned. If no progress was made, 0 is returned. If an error occurs, a negative <i>errno</i>-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An invalid bus object was passed.</p>
<p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus connection has been terminated already.</p>
<p><b>-ECONNRESET</b></p>
<p>The bus connection has been terminated just now.</p>
<p><b>-EBUSY</b></p>
<p>This function is already being called, i.e. <b>sd_bus_process()</b> has been called from a callback function that itself was called by <b>sd_bus_process()</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_process()</b> was added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_wait</b>(3), <b>sd_bus_get_fd</b>(3), <b>sd_bus_message_unref</b>(3), <b>sd-event</b>(3), <b>sd_bus_attach_event</b>(3)</p>
