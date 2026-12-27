---
title: "sd_bus_message_verify_type(3)"
name: "sd_bus_message_verify_type"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_message_verify_type/"
description: "sd_bus_message_verify_type – Check if the message has specified type at the current location"
---

<p>sd_bus_message_verify_type – Check if the message has specified type at the current location</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_message_verify_type(sd_bus_message *m, char type, const char* contents);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_message_verify_type()</b> checks if the complete type at the current location in the message <i>m</i> matches the specified <i>type</i> and <i>contents</i>. If non-zero, parameter <i>type</i> must be one of the types specified in <b>sd_bus_message_append</b>(3). If non-null, parameter <i>contents</i> must be a valid sequence of complete types. If both <i>type</i> and <i>contents</i> are specified <i>type</i> must be a container type.</p>
<p>If <i>type</i> is specified, the type in the message must match. If <i>contents</i> is specified, the type in the message must be a container type with this signature.</p> <h2>RETURN VALUE</h2>
<p>On success, this call returns true if the type matches and zero if not (the message <i>m</i> contains different data or the end of the message has been reached). On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>m</i> or both <i>type</i> and <i>contents</i> are <b>NULL</b>.</p><p>Arguments do not satisfy other constraints listed above.</p> <p><b>-EPERM</b></p>
<p>Message <i>m</i> is not sealed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_message_append</b>(3)</p>
