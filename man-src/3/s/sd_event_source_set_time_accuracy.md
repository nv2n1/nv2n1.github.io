---
title: "sd_event_source_set_time_accuracy(3)"
name: "sd_event_source_set_time_accuracy"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_time_accuracy/"
description: "sd_event_add_time, sd_event_add_time_relative, sd_event_source_get_time, sd_event_source_set_time, sd_event_source_set_time_relative, sd_event_source_get_time_accuracy, sd_event_source_set_time_accuracy, sd_event_source_get_time_clock, sd_event_time_handler_t – Add a timer event source to an event loop"
---

<p>sd_event_add_time, sd_event_add_time_relative, sd_event_source_get_time, sd_event_source_set_time, sd_event_source_set_time_relative, sd_event_source_get_time_accuracy, sd_event_source_set_time_accuracy, sd_event_source_get_time_clock, sd_event_time_handler_t - Add a timer event source to an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event_source sd_event_source;
typedef int (*sd_event_time_handler_t)(sd_event_source *s, uint64_t usec, void *userdata);
int sd_event_add_time(sd_event *event, sd_event_source **source, clockid_t clock, uint64_t usec, uint64_t accuracy, sd_event_time_handler_t handler, void *userdata);
int sd_event_add_time_relative(sd_event *event, sd_event_source **source, clockid_t clock, uint64_t usec, uint64_t accuracy, sd_event_time_handler_t handler, void *userdata);
int sd_event_source_get_time(sd_event_source *source, uint64_t *ret);
int sd_event_source_set_time(sd_event_source *source, uint64_t usec);
int sd_event_source_set_time_relative(sd_event_source *source, uint64_t usec);
int sd_event_source_get_time_accuracy(sd_event_source *source, uint64_t *ret);
int sd_event_source_set_time_accuracy(sd_event_source *source, uint64_t usec);
int sd_event_source_get_time_clock(sd_event_source *source, clockid_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_add_time()</b> adds a new timer event source to an event loop. The event loop object is specified in the <i>event</i> parameter, the event source object is returned in the <i>source</i> parameter. The <i>clock</i> parameter takes a clock identifier, one of <b>CLOCK_REALTIME</b>, <b>CLOCK_MONOTONIC</b>, <b>CLOCK_BOOTTIME</b>, <b>CLOCK_REALTIME_ALARM</b>, or <b>CLOCK_BOOTTIME_ALARM</b>. See <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2) for details regarding the various types of clocks. The <i>usec</i> parameter specifies the earliest time, in microseconds (μs), relative to the clock's epoch, when the timer shall be triggered. If a time already in the past is specified (including <b>0</b>), this timer source &quot;fires&quot; immediately and is ready to be dispatched. If the parameter is specified as <b>UINT64_MAX</b> the timer event will never elapse, which may be used as an alternative to explicitly disabling a timer event source with <b>sd_event_source_set_enabled</b>(3). The <i>accuracy</i> parameter specifies an additional accuracy value in μs specifying how much the timer event may be delayed. Use <b>0</b> to select the default accuracy (250ms). Use 1μs for maximum accuracy. Consider specifying 60000000μs (1min) or larger for long-running events that may be delayed substantially. Picking higher accuracy values allows the system to coalesce timer events more aggressively, improving power efficiency.</p>
<p>The <i>handler</i> is a function to call when the timer elapses or <b>NULL</b>. The <i>userdata</i> pointer will be passed to the handler function, and may be chosen freely by the caller. The configured trigger time is also passed to the handler, even if the call actually happens slightly later, subject to the specified accuracy value, the kernel timer slack (see <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)), and additional scheduling latencies. To query the actual time the handler was called use <b>sd_event_now</b>(3). The handler may return negative to signal an error (see below), other return values are ignored. If <i>handler</i> is <b>NULL</b>, a default handler that calls <b>sd_event_exit</b>(3) will be used.</p>
<p>By default, the timer will elapse once (<b>SD_EVENT_ONESHOT</b>), but this may be changed with <b>sd_event_source_set_enabled</b>(3). If the handler function returns a negative error code, it will either be disabled after the invocation, even if the <b>SD_EVENT_ON</b> mode was requested before, or it will cause the loop to terminate, see <b>sd_event_source_set_exit_on_failure</b>(3). Note that a timer event set to <b>SD_EVENT_ON</b> will fire continuously unless its configured time is updated using <b>sd_event_source_set_time()</b>.</p>
<p><b>sd_event_add_time_relative()</b> is like <b>sd_event_add_time()</b>, but takes a relative time specification. It's relative to the current time of the event loop iteration, as returned by <b>sd_event_now</b>(3).</p>
<p>To destroy an event source object use <b>sd_event_source_unref</b>(3), but note that the event source is only removed from the event loop when all references to the event source are dropped. To make sure an event source does not fire anymore, even if it is still referenced, disable the event source using <b>sd_event_source_set_enabled</b>(3) with <b>SD_EVENT_OFF</b>.</p>
<p>If the second parameter of <b>sd_event_add_time()</b> is <b>NULL</b> no reference to the event source object is returned. In this case, the event source is considered &quot;floating&quot;, and will be destroyed implicitly when the event loop itself is destroyed.</p>
<p>If the <i>handler</i> parameter to <b>sd_event_add_time()</b> is <b>NULL</b>, and the event source fires, this will be considered a request to exit the event loop. In this case, the <i>userdata</i> parameter, cast to an integer, is passed as the exit code parameter to <b>sd_event_exit</b>(3).</p>
<p>Use <b>CLOCK_BOOTTIME_ALARM</b> and <b>CLOCK_REALTIME_ALARM</b> to define event sources that may wake up the system from suspend.</p>
<p>In order to set up relative timers (that is, relative to the current time), retrieve the current time via <b>sd_event_now</b>(3), add the desired timespan to it, and use the result as the <i>usec</i> parameter to <b>sd_event_add_time()</b>.</p>
<p>In order to set up repetitive timers (that is, timers that are triggered in regular intervals), set up the timer normally, for the first invocation. Each time the event handler is invoked, update the timer's trigger time with <b>sd_event_source_set_time</b>(3) for the next timer iteration, and reenable the timer using <b>sd_event_source_set_enabled()</b>. To calculate the next point in time to pass to <b>sd_event_source_set_time()</b>, either use as base the <i>usec</i> parameter passed to the timer callback, or the timestamp returned by <b>sd_event_now()</b>. In the former case timer events will be regular, while in the latter case, the scheduling latency will keep accumulating on the timer.</p>
<p><b>sd_event_source_get_time()</b> retrieves the configured time value of an event source created previously with <b>sd_event_add_time()</b> or <b>sd_event_add_time_relative()</b>. It takes the event source object and a pointer to a variable to store the time in, relative to the selected clock's epoch, in μs. The returned value is relative to the epoch, even if the event source was created with a relative time via <b>sd_event_add_time_relative()</b>.</p>
<p><b>sd_event_source_set_time()</b> changes the time of an event source created previously with <b>sd_event_add_time()</b> or <b>sd_event_add_time_relative()</b>. It takes the event source object and a time relative to the selected clock's epoch, in μs.</p>
<p><b>sd_event_source_set_time_relative()</b> is similar to <b>sd_event_source_set_time()</b>, but takes a time relative to the current time of the event loop iteration, as returned by <b>sd_event_now()</b>.</p>
<p><b>sd_event_source_get_time_accuracy()</b> retrieves the configured accuracy value of an event source created previously with <b>sd_event_add_time()</b>. It takes the event source object and a pointer to a variable to store the accuracy in. The accuracy is specified in μs.</p>
<p><b>sd_event_source_set_time_accuracy()</b> changes the configured accuracy of a timer event source created previously with <b>sd_event_add_time()</b>. It takes the event source object and accuracy, in μs.</p>
<p><b>sd_event_source_get_time_clock()</b> retrieves the configured clock of an event source created previously with <b>sd_event_add_time()</b>. It takes the event source object and a pointer to a variable to store the clock identifier in.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned values may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate an object.</p>
<p><b>-EINVAL</b></p>
<p>An invalid argument has been passed.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EOPNOTSUPP</b></p>
<p>The selected clock is not supported by the event loop implementation.</p>
<p><b>-EDOM</b></p>
<p>The passed event source is not a timer event source.</p>
<p><b>-EOVERFLOW</b></p>
<p>The passed relative time is outside of the allowed range for time values (i.e. the specified value added to the current time is outside the 64 bit unsigned integer range).</p><p>Added in version 247.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_add_time()</b>, <b>sd_event_source_get_time()</b>, <b>sd_event_source_set_time()</b>, <b>sd_event_source_get_time_accuracy()</b>, <b>sd_event_source_set_time_accuracy()</b>, and <b>sd_event_source_get_time_clock()</b> were added in version 213.</p>
<p><b>sd_event_time_handler_t()</b> was added in version 217.</p>
<p><b>sd_event_add_time_relative()</b> and <b>sd_event_source_set_time_relative()</b> were added in version 247.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_now</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_floating</b>(3), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timerfd_create/">timerfd_create</a></b>(2), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
