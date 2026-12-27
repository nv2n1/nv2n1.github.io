---
title: "sd_event_source_set_ratelimit_expire_callback(3)"
name: "sd_event_source_set_ratelimit_expire_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_ratelimit_expire_callback/"
description: "sd_event_source_set_ratelimit, sd_event_source_get_ratelimit, sd_event_source_is_ratelimited, sd_event_source_set_ratelimit_expire_callback, sd_event_source_leave_ratelimit – Configure rate limiting on event sources"
---

<p>sd_event_source_set_ratelimit, sd_event_source_get_ratelimit, sd_event_source_is_ratelimited, sd_event_source_set_ratelimit_expire_callback, sd_event_source_leave_ratelimit – Configure rate limiting on event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_source_set_ratelimit(sd_event_source *source, uint64_t interval_usec, unsigned burst);
int sd_event_source_get_ratelimit(sd_event_source *source, uint64_t* ret_interval_usec, unsigned* ret_burst);
int sd_event_source_is_ratelimited(sd_event_source *source);
int sd_event_source_set_ratelimit_expire_callback(sd_event_source *source, sd_event_handler_tcallback);
int sd_event_source_leave_ratelimit(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_ratelimit()</b> may be used to enforce rate limiting on an event source. When used an event source will be temporarily turned off when it fires more often then a specified burst number within a specified time interval. This is useful as simple mechanism to avoid event source starvation if high priority event sources fire very frequently.</p>
<p>Pass the event source to operate on as first argument, a time interval in microseconds as second argument and a maximum dispatch limit (&quot;burst&quot;) as third parameter. Whenever the event source is dispatched more often than the specified burst within the specified interval it is placed in a mode similar to being disabled with <b>sd_event_source_set_enabled</b>(3) and the <b>SD_EVENT_OFF</b> parameter. However, it is disabled only temporarily – once the specified interval is over regular operation resumes. It is again disabled temporarily once the specified rate limiting is hit the next time. If either the interval or the burst value are specified as zero, rate limiting is turned off. By default, event sources do not have rate limiting enabled. Note that rate limiting and disabling via <b>sd_event_source_set_enabled()</b> are independent of each other, and an event source will only effect event loop wake-ups and is dispatched while it both is enabled and rate limiting is not in effect.</p>
<p><b>sd_event_source_get_ratelimit()</b> may be used to query the current rate limiting parameters set on the event source object <i>source</i>. The previously set interval and burst vales are returned in the second and third argument.</p>
<p><b>sd_event_source_is_ratelimited()</b> may be used to query whether the event source is currently affected by rate limiting, i.e. it has recently hit the rate limit and is currently temporarily disabled due to that.</p>
<p><b>sd_event_source_set_ratelimit_expire_callback()</b> may be used to set a callback function that is invoked every time the event source leaves rate limited state. Note that function is called in the same event loop iteration in which state transition occurred.</p>
<p><b>sd_event_source_leave_ratelimit()</b> may be used to immediately reenable an event source that was temporarily disabled due to rate limiting. This will reset the ratelimit counters for the current time interval.</p>
<p>Rate limiting is currently implemented for I/O, timer, signal, defer and inotify event sources.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_ratelimit()</b>, <b>sd_event_source_set_ratelimit_expire_callback</b> and <b>sd_event_source_get_ratelimit()</b> return a non-negative integer. On failure, they return a negative errno-style error code. <b>sd_event_source_is_ratelimited()</b> returns zero if rate limiting is currently not in effect and greater than zero if it is in effect; it returns a negative errno-style error code on failure. <b>sd_event_source_leave_ratelimit()</b> returns zero if rate limiting was not in effect on the specified event source, and positive if it was and rate limiting is now turned off again; it returns a negative errno-style error code on failure.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p><p>Added in version 248.</p> <p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p><p>Added in version 248.</p> <p><b>-EDOM</b></p>
<p>It was attempted to use the rate limiting feature on an event source type that does not support rate limiting.</p><p>Added in version 248.</p> <p><b>-ENOEXEC</b></p>
<p><b>sd_event_source_get_ratelimit()</b> was called on an event source that does not have rate limiting configured.</p><p>Added in version 248.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_ratelimit()</b>, <b>sd_event_source_get_ratelimit()</b>, and <b>sd_event_source_is_ratelimited()</b> were added in version 248.</p>
<p><b>sd_event_source_set_ratelimit_expire_callback()</b> was added in version 250.</p>
<p><b>sd_event_source_leave_ratelimit()</b> was added in version 254.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3)</p>
