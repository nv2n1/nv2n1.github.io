---
title: "sd_bus_message_sensitive(3)"
name: "sd_bus_message_sensitive"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_sensitive/"
description: "sd_bus_message_sensitive – Mark a message object as containing sensitive data"
---

<p>sd_bus_message_sensitive – Mark a message object as containing sensitive data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_sensitive(sd_bus_message *message);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_sensitive()</b> marks an allocated bus message as containing sensitive data. This ensures that the message data is carefully removed from memory (specifically, overwritten with zero bytes) when released. It is recommended to mark all incoming and outgoing messages like this that contain security credentials and similar data that should be dealt with carefully. Note that it is not possible to unmark messages like this, it is a one way operation. If a message is already marked sensitive and then marked sensitive a second time the message remains marked so and no further operation is executed.</p>
<p>As a safety precaution all messages that are created as reply to messages that are marked sensitive are also implicitly marked so.</p> <h2>RETURN VALUE</h2>
<p>On success, this functions return 0 or a positive integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>message</i> parameter is <b>NULL</b>.</p><p>Added in version 245.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_message_sensitive()</b> was added in version 245.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_new_method_call</b>(3)</p>
