---
title: "sd_bus_message_get_reply_cookie(3)"
name: "sd_bus_message_get_reply_cookie"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_get_reply_cookie/"
description: "sd_bus_message_get_cookie, sd_bus_message_get_reply_cookie – Returns the transaction cookie of a message"
---

<p>sd_bus_message_get_cookie, sd_bus_message_get_reply_cookie – Returns the transaction cookie of a message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_get_cookie(sd_bus_message *message, uint64_t *cookie);
int sd_bus_message_get_reply_cookie(sd_bus_message *message, uint64_t *cookie);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_get_cookie()</b> returns the transaction cookie of a message. The cookie uniquely identifies a message within each bus peer, but is not globally unique. It is assigned when a message is sent.</p>
<p><b>sd_bus_message_get_reply_cookie()</b> returns the transaction cookie of the message the specified message is a response to. When a reply message is generated for a method call message, its cookie is copied over into this field. Note that while every message that is transferred is identified by a cookie, only response messages carry a reply cookie field.</p>
<p>Both functions take a message object as first parameter and a place to store the 64-bit cookie in.</p> <h2>RETURN VALUE</h2>
<p>On success, these calls return 0 or a positive integer. On failure, they return a negative errno-style error code.</p>
<p>On success, the cookie/reply cookie is returned in the specified 64-bit unsigned integer variable.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>A specified parameter is invalid.</p>
<p><b>-ENODATA</b></p>
<p>No cookie has been assigned to this message. This either indicates that the message has not been sent yet and hence has no cookie assigned, or that the message is not a method response message and hence carries a reply cookie field.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_get_cookie()</b> and <b>sd_bus_message_get_reply_cookie()</b> were added in version 209.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3)</p>
