---
title: "sd_bus_message_skip(3)"
name: "sd_bus_message_skip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_skip/"
description: "sd_bus_message_skip – Skip elements in a bus message"
---

<p>sd_bus_message_skip – Skip elements in a bus message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_skip(sd_bus_message *m, const char* types);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_skip()</b> is somewhat similar to <b>sd_bus_message_read</b>(3), but instead of reading the contents of the message, it only moves the &quot;read pointer&quot;. Subsequent read operations will read the elements that are after the elements that were skipped.</p>
<p>The <i>types</i> argument has the same meaning as in <b>sd_bus_message_read()</b>. It may also be <b>NULL</b>, to skip a single element of any type.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_message_skip()</b> returns 0 or a positive integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>m</i> parameter is <b>NULL</b>.</p>
<p><b>-EBADMSG</b></p>
<p>The message cannot be parsed.</p>
<p><b>-EPERM</b></p>
<p>The message is not sealed.</p>
<p><b>-ENXIO</b></p>
<p>The message end has been reached and the requested elements cannot be read.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_skip()</b> was added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read</b>(3), <b>sd_bus_message_read_basic</b>(3)</p>
