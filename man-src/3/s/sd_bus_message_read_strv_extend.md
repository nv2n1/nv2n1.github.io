---
title: "sd_bus_message_read_strv_extend(3)"
name: "sd_bus_message_read_strv_extend"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_read_strv_extend/"
description: "sd_bus_message_read_strv, sd_bus_message_read_strv_extend – Access an array of strings in a message"
---

<p>sd_bus_message_read_strv, sd_bus_message_read_strv_extend – Access an array of strings in a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_read_strv(sd_bus_message *m, char ***l);
int sd_bus_message_read_strv_extend(sd_bus_message *m, char ***l);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_read_strv()</b> reads an array of string-like items from the message <i>m</i>. The &quot;read pointer&quot; in the message must be right before an array of strings (D-Bus type &quot;as&quot;), object paths (D-Bus type &quot;ao&quot;), or signatures (D-Bus type &quot;ag&quot;). On success, a pointer to a <b>NULL</b>-terminated array of strings (strv) is returned in the output parameter <i>l</i>. Note that ownership of this array is transferred to the caller. Hence, the caller is responsible for freeing this array and its contents. Also note that as a matter of optimization, if an empty array is encountered a <b>NULL</b> pointer might be returned here, and should be considered equivalent to an array with zero entries.</p>
<p><b>sd_bus_message_read_strv_extend()</b> is similar, but the second parameter is an input-output parameter. If <i>*l</i> is <b>NULL</b>, if behaves identically to <b>sd_bus_message_read_strv()</b>. Otherwise, <i>*l</i> must point to a strv, which will be reallocated and extended with additional strings. This function is particularly useful when combining multiple lists of strings in a message or messages into a single array of strings.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>m</i> or <i>l</i> are <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The message is not sealed.</p><p>Added in version 246.</p> <p><b>-EBADMSG</b></p>
<p>The message cannot be parsed.</p><p>Added in version 246.</p> <p><b>-ENXIO</b></p>
<p>The message &quot;read pointer&quot; is not right before an array of the appropriate type.</p><p>Added in version 248.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_read_strv()</b> was added in version 246.</p>
<p><b>sd_bus_message_read_strv_extend()</b> was added in version 252.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_read</b>(3)</p>
