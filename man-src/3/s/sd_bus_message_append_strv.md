---
title: "sd_bus_message_append_strv(3)"
name: "sd_bus_message_append_strv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_append_strv/"
description: "sd_bus_message_append_strv – Attach an array of strings to a message"
---

<p>sd_bus_message_append_strv – Attach an array of strings to a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_append_strv(sd_bus_message *m, char **l);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sd_bus_message_append()</b> function can be used to append an array of strings to message <i>m</i>. The parameter <i>l</i> shall point to a <b>NULL</b>-terminated array of pointers to <b>NUL</b>-terminated strings. Each string must satisfy the same constraints as described for the &quot;s&quot; type in <b>sd_bus_message_append_basic</b>(3).</p>
<p>The memory pointed at by <i>p</i> and the contents of the strings themselves are copied into the memory area containing the message and may be changed after this call. Note that the signature of <i>l</i> parameter is to be treated as <b>const char *const *</b>, and the contents will not be modified.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns 0 or a positive integer. On failure, a negative errno-style error code is returned.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>Specified parameter is invalid.</p>
<p><b>-EPERM</b></p>
<p>Message has been sealed.</p>
<p><b>-ESTALE</b></p>
<p>Message is in invalid state.</p>
<p><b>-ENXIO</b></p>
<p>Message cannot be appended to.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append</b>(3), <b>sd_bus_message_append_array</b>(3), <b>The D-Bus specification</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
