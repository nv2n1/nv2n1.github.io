---
title: "sd_bus_message_copy(3)"
name: "sd_bus_message_copy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_copy/"
description: "sd_bus_message_copy – Copy the contents of one message to another"
---

<p>sd_bus_message_copy – Copy the contents of one message to another</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_copy(sd_bus_message *m, sd_bus_message *source, int all);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_copy()</b> copies the contents from message <i>source</i> to <i>m</i>. If <i>all</i> is false, a single complete type is copied (basic or container). If <i>all</i> is true, the contents are copied until the end of the currently open container or the end of <i>source</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns true if anything was copied, and false if there was nothing to copy. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> or <i>m</i> are <b>NULL</b>.</p>
<p><b>-EPERM</b></p>
<p>Message <i>m</i> has been sealed or <i>source</i> has <i>not</i> been sealed.</p>
<p><b>-ESTALE</b></p>
<p>Destination message is in invalid state.</p>
<p><b>-ENXIO</b></p>
<p>Destination message cannot be appended to.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append</b>(3)</p>
