---
title: "sd_event_source_set_prepare(3)"
name: "sd_event_source_set_prepare"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_prepare/"
description: "sd_event_source_set_prepare – Set a preparation callback for event sources"
---

<p>sd_event_source_set_prepare – Set a preparation callback for event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_source_set_prepare(sd_event_source *source, sd_event_handler_t callback);
typedef int (*sd_event_handler_t)(sd_event_source *s, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_prepare()</b> may be used to set a preparation callback for the event source object specified as <i>source</i>. The callback function specified as <i>callback</i> will be invoked immediately before the event loop goes to sleep to wait for incoming events. It is invoked with the user data pointer passed when the event source was created. The event source will be disabled if the callback function returns a negative error code. The callback function may be used to reconfigure the precise events to wait for. If the <i>callback</i> parameter is passed as <b>NULL</b> the callback function is reset.</p>
<p>Event source objects have no preparation callback associated when they are first created with calls such as <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3). Preparation callback functions are supported for all event source types with the exception of those created with <b>sd_event_add_exit</b>(3). Preparation callback functions are dispatched in the order indicated by the event source's priority field, as set with <b>sd_event_source_set_priority</b>(3). Preparation callbacks of disabled event sources (see <b>sd_event_source_set_enabled</b>(3)) are not invoked.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_prepare()</b> returns a non-negative integer. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EDOM</b></p>
<p>The specified event source has been created with <b>sd_event_add_exit</b>(3).</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_prepare()</b> and <b>sd_event_handler_t()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_userdata</b>(3)</p>
