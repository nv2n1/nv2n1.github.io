---
title: "sd_bus_get_timeout(3)"
name: "sd_bus_get_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_timeout/"
description: "sd_bus_get_fd, sd_bus_get_events, sd_bus_get_timeout – Get the file descriptor, I/O events and timeout to wait for from a message bus object"
---

<p>sd_bus_get_fd, sd_bus_get_events, sd_bus_get_timeout – Get the file descriptor, I/O events and timeout to wait for from a message bus object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_get_fd(sd_bus *bus);
int sd_bus_get_events(sd_bus *bus);
int sd_bus_get_timeout(sd_bus *bus, uint64_t *timeout_usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_get_fd()</b> returns the file descriptor used to communicate from a message bus object. This descriptor can be used with <b><a href="/docs/linux/man/3-poll/">poll</a></b>(3) or a similar function to wait for I/O events on the specified bus connection object. If the bus object was configured with the <b>sd_bus_set_fd()</b> function, then the <i>input_fd</i> file descriptor used in that call is returned.</p>
<p><b>sd_bus_get_events()</b> returns the I/O events to wait for, suitable for passing to <b>poll()</b> or a similar call. Returns a combination of <b>POLLIN</b>, <b>POLLOUT</b>, ... events, or negative on error.</p>
<p><b>sd_bus_get_timeout()</b> returns the <i>absolute</i> timeout in μs, from which the relative timeout to pass to <b>poll()</b> (or a similar call) can be derived, when waiting for events on the specified bus connection. The returned timeout may be zero, in which case a subsequent I/O polling call should be invoked in non-blocking mode. The returned timeout may be <b>UINT64_MAX</b> in which case the I/O polling call may block indefinitely, without any applied timeout. Note that the returned timeout should be considered only a maximum sleeping time. It is permissible (and even expected) that shorter timeouts are used by the calling program, in case other event sources are polled in the same event loop. Note that the returned time-value is absolute, based of <b>CLOCK_MONOTONIC</b> and specified in microseconds. When converting this value in order to pass it as third argument to <b>poll()</b> (which expects relative milliseconds), care should be taken to convert to a relative time and use a division that rounds up to ensure the I/O polling operation does not sleep for shorter than necessary, which might result in unintended busy looping (alternatively, use <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2) instead of plain <b>poll()</b>, which understands timeouts with nano-second granularity).</p>
<p>These three functions are useful to hook up a bus connection object with an external or manual event loop involving <b>poll()</b> or a similar I/O polling call. Before each invocation of the I/O polling call, all three functions should be invoked: the file descriptor returned by <b>sd_bus_get_fd()</b> should be polled for the events indicated by <b>sd_bus_get_events()</b>, and the I/O call should block for that up to the timeout returned by <b>sd_bus_get_timeout()</b>. After each I/O polling call the bus connection needs to process incoming or outgoing data, by invoking <b>sd_bus_process</b>(3).</p>
<p>Note that these functions are only one of three supported ways to implement I/O event handling for bus connections. Alternatively use <b>sd_bus_attach_event</b>(3) to attach a bus connection to an <b>sd-event</b>(3) event loop. Or use <b>sd_bus_wait</b>(3) as a simple synchronous, blocking I/O waiting call.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_get_fd()</b> returns the file descriptor used for communication. On failure, it returns a negative errno-style error code.</p>
<p>On success, <b>sd_bus_get_events()</b> returns the I/O event mask to use for I/O event watching. On failure, it returns a negative errno-style error code.</p>
<p>On success, <b>sd_bus_get_timeout()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An invalid bus object was passed.</p>
<p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p>
<p><b>-ENOTCONN</b></p>
<p>The bus connection has been terminated.</p>
<p><b>-EPERM</b></p>
<p>Two distinct file descriptors were passed for input and output using <b>sd_bus_set_fd()</b>, which <b>sd_bus_get_fd()</b> cannot return.</p>
<p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_get_fd()</b>, <b>sd_bus_get_events()</b>, and <b>sd_bus_get_timeout()</b> were added in version 221.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_process</b>(3), <b>sd_bus_attach_event</b>(3), <b>sd_bus_wait</b>(3), <b>sd_bus_set_fd</b>(3), <b><a href="/docs/linux/man/3-poll/">poll</a></b>(3)</p>
