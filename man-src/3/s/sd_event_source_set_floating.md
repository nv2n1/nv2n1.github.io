---
title: "sd_event_source_set_floating(3)"
name: "sd_event_source_set_floating"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_floating/"
description: "sd_event_source_set_floating, sd_event_source_get_floating – Set or retrieve 'floating' state of event sources"
---

<p>sd_event_source_set_floating, sd_event_source_get_floating – Set or retrieve 'floating' state of event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_source_set_floating(sd_event_source *source, int floating);
int sd_event_source_get_floating(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_floating()</b> takes a boolean and sets the 'floating' state of the specified event source object. This is used to change the direction of reference counts for the object and the event loop it is associated with. In non-floating mode, the event source object holds a reference to the event loop object, but not vice versa. The creator of the event source object must hold a reference to it as long as the source should exist. In floating mode, the event loop holds a reference to the source object, and will decrease the reference count when being freed. This means that a reference to the event loop should be held to prevent both from being destroyed.</p>
<p>Various calls that allocate event source objects (i.e. <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3) and similar) will automatically set an event source object to 'floating' mode if the caller passed <b>NULL</b> in the parameter used to return a reference to the event source object. Nevertheless, it may be necessary to gain temporary access to the source object, for example to adjust event source properties after allocation (e.g. its priority or description string). In those cases the object may be created in non-floating mode, and the returned reference used to adjust the properties, and the object marked as floating afterwards, and the reference in the caller dropped.</p>
<p><b>sd_event_source_get_floating()</b> may be used to query the current 'floating' state of the event source object <i>source</i>. It returns zero if 'floating' mode is off, positive if it is on.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_floating()</b> and <b>sd_event_source_get_floating()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p><p>Added in version 244.</p> <p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p><p>Added in version 244.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_floating()</b> and <b>sd_event_source_get_floating()</b> were added in version 244.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_priority</b>(3)</p>
