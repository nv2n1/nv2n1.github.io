---
title: "sd_bus_message_get_signature(3)"
name: "sd_bus_message_get_signature"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_get_signature/"
description: "sd_bus_message_get_signature, sd_bus_message_is_empty, sd_bus_message_has_signature – Query bus message signature"
---

<p>sd_bus_message_get_signature, sd_bus_message_is_empty, sd_bus_message_has_signature – Query bus message signature</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
const char* sd_bus_message_get_signature(sd_bus_message *message, int complete);
int sd_bus_message_is_empty(sd_bus_message *message);
int sd_bus_message_has_signature(sd_bus_message *message, const char *signature);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_get_signature()</b> returns the signature of message <i>message</i>. If <i>complete</i> is true, the signature of the whole message is returned, and just the signature of the currently open container otherwise.</p>
<p><b>sd_bus_message_is_empty()</b> returns true if the message is empty, i.e. when its signature is empty.</p>
<p><b>sd_bus_message_has_signature()</b> returns true if the signature of the message <i>message</i> matches given <i>signature</i>. Parameter <i>signature</i> may be <b>NULL</b>, this is treated the same as an empty string, which is equivalent to calling <b>sd_bus_message_is_empty()</b>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_bus_message_get_signature()</b> returns the signature, and <b>NULL</b> on error.</p>
<p>The other functions return 0 or a positive integer on success. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>message</i> parameter is <b>NULL</b>.</p>
<p><b>NULL</b></p>
<p>The <i>message</i> parameter is <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_get_signature()</b>, <b>sd_bus_message_is_empty()</b>, and <b>sd_bus_message_has_signature()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_new</b>(3)</p>
