---
title: "sd_bus_message_append_string_iovec(3)"
name: "sd_bus_message_append_string_iovec"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_append_string_iovec/"
description: "sd_bus_message_append_string_memfd, sd_bus_message_append_string_iovec, sd_bus_message_append_string_space – Attach a string to a message"
---

<p>sd_bus_message_append_string_memfd, sd_bus_message_append_string_iovec, sd_bus_message_append_string_space – Attach a string to a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_append_string_memfd(sd_bus_message *m, int memfd);
int sd_bus_message_append_string_iovec(sd_bus_message *m, const struct iovec *iov, unsigned n);
int sd_bus_message_append_string_space(sd_bus_message *m, size_t size, char **s);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>sd_bus_message_append_string_memfd()</b> and <b>sd_bus_message_append_string_iovec()</b> can be used to append a single string (item of type &quot;s&quot;) to message <i>m</i>.</p>
<p>In case of <b>sd_bus_message_append_string_memfd()</b>, the contents of <i>memfd</i> are the string. They must satisfy the same constraints as described for the &quot;s&quot; type in <b>sd_bus_message_append_basic</b>(3).</p>
<p>In case of <b>sd_bus_message_append_string_iovec()</b>, the payload of <i>iov</i> is the string. It must satisfy the same constraints as described for the &quot;s&quot; type in <b>sd_bus_message_append_basic</b>(3).</p>
<p>The <i>iov</i> argument must point to <i>n</i> struct iovec structures. Each structure may have the iov_base field set, in which case the memory pointed to will be copied into the message, or unset, in which case a block of spaces (ASCII 32) of length iov_len will be inserted. The memory pointed at by <i>iov</i> may be changed after this call.</p>
<p>The <b>sd_bus_message_append_string_space()</b> function appends space for a string to message <i>m</i>. It behaves similar to <b>sd_bus_message_append_basic()</b> with type &quot;s&quot;, but instead of copying a string into the message, it returns a pointer to the destination area to the caller in pointer <i>p</i>. Space for the string of length <i>size</i> plus the terminating <b>NUL</b> is allocated.</p> <h2>RETURN VALUE</h2>
<p>On success, those calls return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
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
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append_basic</b>(3), <b>The D-Bus specification</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>The D-Bus specification</dd>
</dl>
<p>https://dbus.freedesktop.org/doc/dbus-specification.html</p>
