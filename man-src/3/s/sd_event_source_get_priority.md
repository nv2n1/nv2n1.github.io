---
title: "sd_event_source_get_priority(3)"
name: "sd_event_source_get_priority"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_priority/"
description: "sd_event_source_set_priority, sd_event_source_get_priority, SD_EVENT_PRIORITY_IMPORTANT, SD_EVENT_PRIORITY_NORMAL, SD_EVENT_PRIORITY_IDLE – Set or retrieve the priority of event sources"
---

<p>sd_event_source_set_priority, sd_event_source_get_priority, SD_EVENT_PRIORITY_IMPORTANT, SD_EVENT_PRIORITY_NORMAL, SD_EVENT_PRIORITY_IDLE – Set or retrieve the priority of event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
enum {
        SD_EVENT_PRIORITY_IMPORTANT = -100,
        SD_EVENT_PRIORITY_NORMAL = 0,
        SD_EVENT_PRIORITY_IDLE = 100,
};
int sd_event_source_set_priority(sd_event_source *source, int64_t priority);
int sd_event_source_get_priority(sd_event_source *source, int64_t *priority);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_priority()</b> may be used to set the priority for the event source object specified as <i>source</i>. The priority is specified as an arbitrary signed 64-bit integer. The priority is initialized to <b>SD_EVENT_PRIORITY_NORMAL</b> (0) when the event source is allocated with a call such as <b>sd_event_add_io</b>(3) or <b>sd_event_add_time</b>(3), and may be changed with this call. If multiple event sources have seen events at the same time, they are dispatched in the order indicated by the event sources' priorities. Event sources with smaller priority values are dispatched first. As well-known points of reference, the constants <b>SD_EVENT_PRIORITY_IMPORTANT</b> (-100), <b>SD_EVENT_PRIORITY_NORMAL</b> (0) and <b>SD_EVENT_PRIORITY_IDLE</b> (100) may be used to indicate event sources that shall be dispatched early, normally or late. It is recommended to specify priorities based on these definitions, and relative to them — however, the full 64-bit signed integer range is available for ordering event sources.</p>
<p>Priorities define the order in which event sources that have seen events are dispatched. Care should be taken to ensure that high-priority event sources (those with negative priority values assigned) do not cause starvation of low-priority event sources (those with positive priority values assigned).</p>
<p>The order in which event sources with the same priority are dispatched is undefined, but the event loop generally tries to dispatch them in the order it learnt about events on them. As the backing kernel primitives do not provide accurate information about the order in which events occurred this is not necessarily reliable. However, it is guaranteed that if events are seen on multiple same-priority event sources at the same time, each one is not dispatched again until all others have been dispatched once. This behavior guarantees that within each priority particular event sources do not starve or dominate the event loop.</p>
<p>The priority of event sources may be changed at any time of their lifetime, with the exception of inotify event sources (i.e. those created with <b>sd_event_add_inotify</b>(3)) whose priority may only be changed in the time between their initial creation and the first subsequent event loop iteration.</p>
<p><b>sd_event_source_get_priority()</b> may be used to query the current priority assigned to the event source object <i>source</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_priority()</b> and <b>sd_event_source_get_priority()</b> return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_priority()</b> and <b>sd_event_source_get_priority()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3)</p>
