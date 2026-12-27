---
title: "sd_event_source_disable_unrefp(3)"
name: "sd_event_source_disable_unrefp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_disable_unrefp/"
description: "sd_event_source_unref, sd_event_source_unrefp, sd_event_source_ref, sd_event_source_disable_unref, sd_event_source_disable_unrefp – Increase or decrease event source reference counters"
---

<p>sd_event_source_unref, sd_event_source_unrefp, sd_event_source_ref, sd_event_source_disable_unref, sd_event_source_disable_unrefp – Increase or decrease event source reference counters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
sd_event_source* sd_event_source_unref(sd_event_source *source);
void sd_event_source_unrefp(sd_event_source **source);
sd_event_source* sd_event_source_ref(sd_event_source *source);
sd_event_source* sd_event_source_disable_unref(sd_event_source *source);
void sd_event_source_disable_unrefp(sd_event_source **source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_unref()</b> may be used to decrement by one the internal reference counter of the event source object specified as <i>source</i>. The reference counter is initially set to one, when the event source is created with calls such as <b>sd_event_add_io</b>(3) or <b>sd_event_add_time</b>(3). When the reference counter reaches zero, the object is detached from the event loop object and destroyed.</p>
<p><b>sd_event_source_unrefp()</b> is similar to <b>sd_event_source_unref()</b> but takes a pointer to a pointer to an <b>sd_event_source</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as inline function.</p>
<p><b>sd_event_source_ref()</b> may be used to increase by one the internal reference counter of the event source object specified as <i>source</i>.</p>
<p><b>sd_event_source_unref()</b>, <b>sd_bus_creds_unrefp()</b> and <b>sd_bus_creds_ref()</b> execute no operation if the passed event source object is <b>NULL</b>.</p>
<p>Note that event source objects stay alive and may be dispatched as long as they have a reference counter greater than zero. In order to drop a reference of an event source and make sure the associated event source handler function is not called anymore it is recommended to combine a call of <b>sd_event_source_unref()</b> with a prior call to <b>sd_event_source_set_enabled()</b> with <b>SD_EVENT_OFF</b> or call <b>sd_event_source_disable_unref()</b>, see below.</p>
<p><b>sd_event_source_disable_unref()</b> combines a call to <b>sd_event_source_set_enabled()</b> with <b>SD_EVENT_OFF</b> with <b>sd_event_source_unref()</b>. This ensures that the source is disabled before the local reference to it is lost. The <i>source</i> parameter is allowed to be <b>NULL</b>.</p>
<p><b>sd_event_source_disable_unrefp()</b> is similar to <b>sd_event_source_unrefp()</b>, but in addition disables the source first. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as inline function.</p> <h2>RETURN VALUE</h2>
<p><b>sd_event_source_unref()</b> and <b>sd_event_source_disable_unref()</b> always return <b>NULL</b>. <b>sd_event_source_ref()</b> always returns the event source object passed in.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_unref()</b>, <b>sd_event_source_unrefp()</b>, and <b>sd_event_source_ref()</b> were added in version 229.</p>
<p><b>sd_event_source_disable_unref()</b> and <b>sd_event_source_disable_unrefp()</b> were added in version 243.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
