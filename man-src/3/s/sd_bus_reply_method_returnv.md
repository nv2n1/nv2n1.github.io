---
title: "sd_bus_reply_method_returnv(3)"
name: "sd_bus_reply_method_returnv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_reply_method_returnv/"
description: "sd_bus_reply_method_return, sd_bus_reply_method_returnv – Reply to a D-Bus method call"
---

<p>sd_bus_reply_method_return, sd_bus_reply_method_returnv – Reply to a D-Bus method call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_reply_method_return(sd_bus_message *call, const char *types, ...);
int sd_bus_reply_method_returnv(sd_bus_message *call, const char *types, va_list ap);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_reply_method_return()</b> sends a reply to the <i>call</i> message. The type string <i>types</i> and the arguments that follow it must adhere to the format described in <b>sd_bus_message_append</b>(3). If no reply is expected to <i>call</i>, this function succeeds without sending a reply.</p> <h2>RETURN VALUE</h2>
<p>On success, this function returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The input parameter <i>call</i> is <b>NULL</b>.</p><p>Message <i>call</i> is not a method call message.</p>
<p>Message <i>call</i> is not attached to a bus.</p>
<p>Message <i>m</i> is not a method reply message.</p>
<p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>Message <i>call</i> has been sealed.</p><p>Added in version 246.</p> <p><b>-ENOTCONN</b></p>
<p>The bus to which message <i>call</i> is attached is not connected.</p><p>Added in version 246.</p> <p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p><p>Added in version 246.</p> <p>In addition, any error returned by <b>sd_bus_send</b>(3) may be returned.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_new_method_return</b>(3)</p>
