---
title: "sd_bus_slot_get_userdata(3)"
name: "sd_bus_slot_get_userdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_slot_get_userdata/"
description: "sd_bus_slot_set_userdata, sd_bus_slot_get_userdata – Set and query the value in the \"userdata\" field"
---

<p>sd_bus_slot_set_userdata, sd_bus_slot_get_userdata – Set and query the value in the &quot;userdata&quot; field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
void* sd_bus_slot_set_userdata(sd_bus_slot* slot, void* userdata);
void* sd_bus_slot_get_userdata(sd_bus_slot* slot);</code></pre><h2>DESCRIPTION</h2>
<p>The userdata pointer allows data to be passed between the point where a callback is registered, for example when a filter is added using <b>sd_bus_add_filter</b>(3) or an asynchronous function call is made using <b>sd_bus_call_async</b>(3), and the point where the callback is called, without having any global state. The pointer has type <b>void*</b> and is not used by the sd-bus functions in any way, except to pass to the callback function.</p>
<p>Usually, the userdata field is set when the slot object is initially registered. <b>sd_bus_slot_set_userdata()</b> may be used to change it later for the bus slot object <i>slot</i>. Previous value of the field is returned. The argument and returned value may be <b>NULL</b>. It will be passed as the <i>userdata</i> argument to the callback function attached to the slot.</p>
<p><b>sd_bus_slot_set_userdata()</b> gets the value of the userdata field in the bus slot object <i>slot</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return the value of the userdata field before the function call. If the <i>slot</i> object is <b>NULL</b>, <b>NULL</b> will be returned to signify an error, but this is not distinguishable from the userdata field value being <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_slot_set_userdata()</b> and <b>sd_bus_slot_get_userdata()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_slot_set_destroy_callback</b>(3), <b>sd_bus_add_match</b>(3), <b>sd_bus_slot_get_current_userdata</b>(3)</p>
