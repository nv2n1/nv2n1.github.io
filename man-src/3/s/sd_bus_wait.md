---
title: "sd_bus_wait(3)"
name: "sd_bus_wait"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_wait/"
description: "sd_bus_wait – Wait for I/O on a bus connection"
---

<p>sd_bus_wait – Wait for I/O on a bus connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_wait(sd_bus *bus, uint64_t timeout_usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_wait()</b> synchronously waits for I/O on the specified bus connection object. This function is supposed to be called whenever <b>sd_bus_process</b>(3) returns zero, indicating that no work is pending on the connection. Internally, this call invokes <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), to wait for I/O on the bus connection. If the <i>timeout_usec</i> parameter is specified, the call will block at most for the specified amount of time in μs. Pass <b>UINT64_MAX</b> to permit it to sleep indefinitely.</p>
<p>After each invocation of <b>sd_bus_wait()</b> the <b>sd_bus_process()</b> call should be invoked in order to process any now pending I/O work.</p>
<p>Note that <b>sd_bus_wait()</b> is suitable only for simple programs as it does not permit waiting for other I/O events. For more complex programs either connect the bus connection object to an external event loop using <b>sd_bus_get_fd</b>(3) or to an <b>sd-event</b>(3) event loop using <b>sd_bus_attach_event</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If any I/O was seen, a positive value is returned, zero otherwise. If an error occurs, a negative <i>errno</i>-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An invalid bus object was passed.</p>
<p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus connection has been terminated already.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_wait()</b> was added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_process</b>(3), <b>sd_bus_get_fd</b>(3), <b>sd-event</b>(3), <b>sd_bus_attach_event</b>(3)</p>
