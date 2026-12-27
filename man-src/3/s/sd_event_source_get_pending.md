---
title: "sd_event_source_get_pending(3)"
name: "sd_event_source_get_pending"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_pending/"
description: "sd_event_source_get_pending – Determine pending state of event sources"
---

<p>sd_event_source_get_pending – Determine pending state of event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_source_get_pending(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_get_pending()</b> may be used to determine whether the event source object specified as <i>source</i> has seen events but has not been dispatched yet (and thus is marked &quot;pending&quot;).</p>
<p>Event source objects initially are not marked pending, when they are created with calls such as <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), with the exception of those created with <b>sd_event_add_defer</b>(3) which are immediately marked pending, and <b>sd_event_add_exit</b>(3) for which the &quot;pending&quot; concept is not defined. For details see the respective manual pages.</p>
<p>In each event loop iteration one event source of those marked pending is dispatched, in the order defined by the event source priority, as set with <b>sd_event_source_set_priority</b>(3).</p>
<p>For I/O event sources, as created with <b>sd_event_add_io</b>(3), the call <b>sd_event_source_get_io_revents</b>(3) may be used to query the type of event pending in more detail.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_get_pending()</b> returns an integer greater than zero when the event source is marked pending, and zero when the event source is not marked pending. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p>
<p><b>-EDOM</b></p>
<p><i>source</i> refers to an event source object created with <b>sd_event_add_exit</b>(3).</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_get_pending()</b> was added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_unref</b>(3)</p>
