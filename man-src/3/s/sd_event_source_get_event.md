---
title: "sd_event_source_get_event(3)"
name: "sd_event_source_get_event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_event/"
description: "sd_event_source_get_event – Retrieve the event loop of an event source"
---

<p>sd_event_source_get_event – Retrieve the event loop of an event source</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
sd_event* sd_event_source_get_event(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_get_event()</b> may be used to retrieve the event loop object the event source object specified as <i>source</i> is associated with. The event loop object is specified when creating an event source object with calls such as <b>sd_event_add_io</b>(3) or <b>sd_event_add_time</b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_get_event()</b> returns the associated event loop object. On failure, it returns <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_get_event()</b> was added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_userdata</b>(3)</p>
