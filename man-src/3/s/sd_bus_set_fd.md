---
title: "sd_bus_set_fd(3)"
name: "sd_bus_set_fd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_set_fd/"
description: "sd_bus_set_fd – Set the file descriptors to use for bus communication"
---

<p>sd_bus_set_fd – Set the file descriptors to use for bus communication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_fd(sd_bus *bus, int input_fd, int output_fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_fd()</b> sets the file descriptors used to communicate by a bus connection object. Both <i>input_fd</i> and <i>output_fd</i> must be valid file descriptors, referring to stream-based file objects (e.g. a stream socket, a pair of pipes or FIFOs, or even a TTY device). <i>input_fd</i> must be readable, and <i>output_fd</i> must be writable. The same file descriptor may be used (and typically is used) as both the input and the output file descriptor. This function must be called before the bus connection is started via <b>sd_bus_start</b>(3).</p>
<p>The bus connection object will take possession of the passed file descriptors and will close them automatically when it is freed. Use <b>sd_bus_set_close_on_exit</b>(3) to turn off this behaviour.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_set_fd()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An invalid bus object was passed.</p><p>Added in version 248.</p> <p><b>-ECHILD</b></p>
<p>The bus connection was allocated in a parent process and is being reused in a child process after <b>fork()</b>.</p><p>Added in version 248.</p> <p><b>-EBADF</b></p>
<p>An invalid file descriptor was passed to <b>sd_bus_set_fd()</b>.</p><p>Added in version 248.</p> <p><b>-ENOPKG</b></p>
<p>The bus cannot be resolved.</p><p>Added in version 248.</p> <p><b>-EPERM</b></p>
<p>The bus connection has already been started.</p><p>Added in version 248.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_fd()</b> was added in version 248.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_get_fd</b>(3), <b>sd_bus_start</b>(3)</p>
