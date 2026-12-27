---
title: "sd_bus_get_n_queued_write(3)"
name: "sd_bus_get_n_queued_write"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_n_queued_write/"
description: "sd_bus_get_n_queued_read, sd_bus_get_n_queued_write – Get the number of pending bus messages in the read and write queues of a bus connection object"
---

<p>sd_bus_get_n_queued_read, sd_bus_get_n_queued_write – Get the number of pending bus messages in the read and write queues of a bus connection object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_get_n_queued_read(sd_bus *bus, uint64_t *ret);
int sd_bus_get_n_queued_write(sd_bus *bus, uint64_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_get_n_queued_read()</b> may be used to query the number of bus messages in the read queue of a bus connection object. The read queue contains all messages read from the transport medium (e.g. network socket) but not yet processed locally. The function expects two arguments: the bus object to query, and a pointer to a 64-bit counter variable to write the current queue size to. Use <b>sd_bus_process()</b> in order to process queued messages, i.e. to reduce the size of the read queue (as well as, in fact, the write queue, see below).</p>
<p>Similarly, <b>sd_bus_get_n_queued_write()</b> may be used to query the number of currently pending bus messages in the write queue of a bus connection object. The write queue contains all messages enqueued into the connection with a call such as <b>sd_bus_send()</b> but not yet written to the transport medium. The expected arguments are similar to <b>sd_bus_get_n_queued_read()</b>. Here too, use <b>sd_bus_process()</b> to reduce the size of the write queue. Alternatively, use <b>sd_bus_flush()</b> to synchronously write out any pending bus messages until the write queue is empty.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The bus connection was created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_get_n_queued_read()</b> and <b>sd_bus_get_n_queued_write()</b> were added in version 238.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_process</b>(3), <b>sd_bus_send</b>(3), <b>sd_bus_flush</b>(3)</p>
