---
title: "sd_bus_message_at_end(3)"
name: "sd_bus_message_at_end"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_at_end/"
description: "sd_bus_message_at_end – Check if a message has been fully read"
---

<p>sd_bus_message_at_end – Check if a message has been fully read</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_at_end(sd_bus_message *m, int complete);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_at_end()</b> returns whether all data from the currently opened container in <i>m</i> or all data from all containers in <i>m</i> has been read. If <i>complete</i> is zero, this function returns whether all data from the currently opened container has been read. If <i>complete</i> is non-zero, this function returns whether all data from all containers in <i>m</i> has been read.</p> <h2>RETURN VALUE</h2>
<p>If all data from all containers or the current container (depending on the value of <i>complete</i>) has been read, <b>sd_bus_message_at_end()</b> returns a positive integer. If there is still data left to be read, it returns zero. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>m</i> parameter is <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The message is not sealed.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_at_end()</b> was added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read</b>(3)</p>
