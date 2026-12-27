---
title: "sd_event_source_get_enabled(3)"
name: "sd_event_source_get_enabled"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_enabled/"
description: "sd_event_source_set_enabled, sd_event_source_get_enabled, SD_EVENT_ON, SD_EVENT_OFF, SD_EVENT_ONESHOT – Enable or disable event sources"
---

<p>sd_event_source_set_enabled, sd_event_source_get_enabled, SD_EVENT_ON, SD_EVENT_OFF, SD_EVENT_ONESHOT – Enable or disable event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
enum {
        SD_EVENT_OFF = 0,
        SD_EVENT_ON = 1,
        SD_EVENT_ONESHOT = -1,
};
int sd_event_source_set_enabled(sd_event_source *source, int enabled);
int sd_event_source_get_enabled(sd_event_source *source, int *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_enabled()</b> may be used to enable or disable the event source object specified as <i>source</i>. The <i>enabled</i> parameter takes one of <b>SD_EVENT_ON</b> (to enable), <b>SD_EVENT_OFF</b> (to disable) or <b>SD_EVENT_ONESHOT</b>. If invoked with <b>SD_EVENT_ONESHOT</b> the event source will be enabled but automatically reset to <b>SD_EVENT_OFF</b> after one dispatch. For <b>SD_EVENT_OFF</b>, the event source <i>source</i> may be <b>NULL</b>, in which case the function does nothing. Otherwise, <i>source</i> must be a valid pointer to an sd_event_source object.</p>
<p>Event sources that are disabled will not result in event loop wakeups and will not be dispatched, until they are enabled again.</p>
<p><b>sd_event_source_get_enabled()</b> may be used to query whether the event source object <i>source</i> is currently enabled or not. If both the <i>source</i> and the output parameter <i>ret</i> are <b>NULL</b>, this function returns false. Otherwise, <i>source</i> must be a valid pointer to an sd_event_source object. If the output parameter <i>ret</i> is not <b>NULL</b>, it is set to the enablement state (one of <b>SD_EVENT_ON</b>, <b>SD_EVENT_OFF</b>, <b>SD_EVENT_ONESHOT</b>). The function also returns true if the event source is not disabled.</p>
<p>Event source objects are enabled when they are first created with calls such as <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3). However, depending on the event source type they are enabled continuously (<b>SD_EVENT_ON</b>) or only for a single invocation of the event source handler (<b>SD_EVENT_ONESHOT</b>). For details see the respective manual pages.</p>
<p>As event source objects stay active and may be dispatched as long as there is at least one reference to them, in many cases it is a good idea to combine a call to <b>sd_event_source_unref</b>(3) with a prior call to <b>sd_event_source_set_enabled()</b> with <b>SD_EVENT_OFF</b>, to ensure the event source is not dispatched again until all other remaining references are dropped.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_enabled()</b> returns a non-negative integer. <b>sd_event_source_get_enabled()</b> returns zero if the source is disabled (<b>SD_EVENT_OFF</b>) and a positive integer otherwise. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_enabled()</b> and <b>sd_event_source_get_enabled()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_unref</b>(3), <b>sd_event_source_set_ratelimit</b>(3)</p>
