---
title: "sd_bus_slot_get_description(3)"
name: "sd_bus_slot_get_description"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_slot_get_description/"
description: "sd_bus_slot_set_description, sd_bus_slot_get_description – Set or query the description of bus slot objects"
---

<p>sd_bus_slot_set_description, sd_bus_slot_get_description – Set or query the description of bus slot objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_slot_set_description(sd_bus_slot* slot, const char *description);
int sd_bus_slot_get_description(sd_bus_slot* bus, const char **description);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_slot_set_description()</b> sets the description string that is used in logging to the specified string. The string is copied internally and freed when the bus slot object is deallocated. The <i>description</i> argument may be <b>NULL</b>, in which case the description is unset.</p>
<p><b>sd_bus_slot_get_description()</b> returns a description string in <i>description</i>. If the string is not set, e.g. with <b>sd_bus_slot_set_description()</b>, and the slot is a bus match callback slot, the match string will be returned. Otherwise, <b>-ENXIO</b> is returned.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An required argument is <b>NULL</b>.</p>
<p><b>-ENXIO</b></p>
<p>The bus slot object has no description.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_slot_set_description()</b> and <b>sd_bus_slot_get_description()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_slot_ref</b>(3), <b>sd_bus_slot_set_userdata</b>(3)</p>
