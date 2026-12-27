---
title: "sd_bus_slot_unrefp(3)"
name: "sd_bus_slot_unrefp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_slot_unrefp/"
description: "sd_bus_slot_ref, sd_bus_slot_unref, sd_bus_slot_unrefp – Create and destroy references to a bus slot object"
---

<p>sd_bus_slot_ref, sd_bus_slot_unref, sd_bus_slot_unrefp – Create and destroy references to a bus slot object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
sd_bus_slot *sd_bus_slot_ref(sd_bus_slot *slot);
sd_bus_slot *sd_bus_slot_unref(sd_bus_slot *slot);
void sd_bus_slot_unrefp(sd_bus_slot **slotp);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_slot_ref()</b> increases the internal reference counter of <i>slot</i> by one.</p>
<p><b>sd_bus_slot_unref()</b> decreases the internal reference counter of <i>slot</i> by one. Once the reference count has dropped to zero, slot object is destroyed and cannot be used anymore, so further calls to <b>sd_bus_slot_ref()</b> or <b>sd_bus_slot_unref()</b> are illegal.</p>
<p><b>sd_bus_slot_unrefp()</b> is similar to <b>sd_bus_slot_unref()</b> but takes a pointer to a pointer to an <b>sd_bus_slot</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. See <b>sd_bus_new</b>(3) for an example how to use the cleanup attribute.</p>
<p><b>sd_bus_slot_ref()</b> and <b>sd_bus_slot_unref()</b> execute no operation if the passed in bus object address is <b>NULL</b>. <b>sd_bus_slot_unrefp()</b> will first dereference its argument, which must not be <b>NULL</b>, and will execute no operation if <i>that</i> is <b>NULL</b>.</p> <h2>RETURN VALUE</h2>
<p><b>sd_bus_slot_ref()</b> always returns the argument.</p>
<p><b>sd_bus_slot_unref()</b> always returns <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_slot_ref()</b>, <b>sd_bus_slot_unref()</b>, and <b>sd_bus_slot_unrefp()</b> were added in version 240.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_message_new</b>(3), <b>sd_bus_call_method_async</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
