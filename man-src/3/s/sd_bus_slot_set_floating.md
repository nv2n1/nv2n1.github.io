---
title: "sd_bus_slot_set_floating(3)"
name: "sd_bus_slot_set_floating"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_slot_set_floating/"
description: "sd_bus_slot_set_floating, sd_bus_slot_get_floating – Control whether a bus slot object is \"floating\""
---

<p>sd_bus_slot_set_floating, sd_bus_slot_get_floating – Control whether a bus slot object is &quot;floating&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_slot_set_floating(sd_bus_slot *slot, int b);
int sd_bus_slot_get_floating(sd_bus_slot *slot);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_slot_set_floating()</b> controls whether the specified bus slot object <i>slot</i> shall be &quot;floating&quot; or not. A floating bus slot object's lifetime is bound to the lifetime of the bus object it is associated with, meaning that it remains allocated as long as the bus object itself and is freed automatically when the bus object is freed. Regular (i.e. non-floating) bus slot objects keep the bus referenced, hence the bus object remains allocated at least as long as there remains at least one referenced bus slot object around. The floating state hence controls the direction of referencing between the bus object and the bus slot objects: if floating the bus pins the bus slot, and otherwise the bus slot pins the bus objects. Use <b>sd_bus_slot_set_floating()</b> to switch between both modes: if the <i>b</i> parameter is zero, the slot object is made into a regular (non-floating) slot object, otherwise it is made into a floating slot object.</p>
<p>Bus slot objects may be allocated with calls such as <b>sd_bus_add_match</b>(3). If the <i>slot</i> of these functions is non-<b>NULL</b> the slot object will be of the regular kind (i.e. non-floating), otherwise it will be created floating. With <b>sd_bus_slot_set_floating()</b> a bus slot object allocated as regular can be converted into a floating object and back. This is particularly useful for creating a bus slot object, then changing parameters of it, and then turning it into a floating object, whose lifecycle is managed by the bus object.</p>
<p><b>sd_bus_slot_get_floating()</b> returns the current floating state of the specified bus slot object. It returns negative on error, zero if the bus slot object is a regular (non-floating) object and positive otherwise.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>slot</i> parameter is <b>NULL</b>.</p>
<p><b>-ECHILD</b></p>
<p>The bus connection has been created in a different process, library or module instance.</p>
<p><b>-ESTALE</b></p>
<p>The bus object the specified bus slot object is associated with has already been freed, and hence no change in the floating state can be made anymore.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_slot_set_floating()</b> and <b>sd_bus_slot_get_floating()</b> were added in version 239.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_slot_set_destroy_callback</b>(3), <b>sd_bus_add_match</b>(3)</p>
