---
title: "sd_event_get_iteration(3)"
name: "sd_event_get_iteration"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_get_iteration/"
description: "sd_event_wait, sd_event_prepare, sd_event_dispatch, sd_event_get_state, sd_event_get_iteration, SD_EVENT_INITIAL, SD_EVENT_PREPARING, SD_EVENT_ARMED, SD_EVENT_PENDING, SD_EVENT_RUNNING, SD_EVENT_EXITING, SD_EVENT_FINISHED – Low-level event loop operations"
---

<p>sd_event_wait, sd_event_prepare, sd_event_dispatch, sd_event_get_state, sd_event_get_iteration, SD_EVENT_INITIAL, SD_EVENT_PREPARING, SD_EVENT_ARMED, SD_EVENT_PENDING, SD_EVENT_RUNNING, SD_EVENT_EXITING, SD_EVENT_FINISHED - Low-level event loop operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
enum {
        SD_EVENT_INITIAL,
        SD_EVENT_PREPARING,
        SD_EVENT_ARMED,
        SD_EVENT_PENDING,
        SD_EVENT_RUNNING,
        SD_EVENT_EXITING,
        SD_EVENT_FINISHED,
};
int sd_event_prepare(sd_event *event);
int sd_event_wait(sd_event *event, uint64_t usec);
int sd_event_dispatch(sd_event *event);
int sd_event_get_state(sd_event *event);
int sd_event_get_iteration(sd_event *event, uint64_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p>The low-level <b>sd_event_prepare()</b>, <b>sd_event_wait()</b> and <b>sd_event_dispatch()</b> functions may be used to execute specific phases of an event loop. See <b>sd_event_run</b>(3) and <b>sd_event_loop</b>(3) for higher-level functions that execute individual but complete iterations of an event loop or run it continuously.</p>
<p><b>sd_event_prepare()</b> checks for pending events and arms necessary timers. If any events are ready to be processed (&quot;pending&quot;), it returns a positive, non-zero value, and the caller should process these events with <b>sd_event_dispatch()</b>.</p>
<p><b>sd_event_dispatch()</b> dispatches the highest priority event source that has a pending event. On success, <b>sd_event_dispatch()</b> returns either zero, which indicates that no further event sources may be dispatched and exiting of the event loop was requested via <b>sd_event_exit</b>(3); or a positive non-zero value, which means that an event source was dispatched and the loop returned to its initial state, and the caller should initiate the next event loop iteration by invoking <b>sd_event_prepare()</b> again.</p>
<p>In case <b>sd_event_prepare()</b> returned zero, <b>sd_event_wait()</b> should be called to wait for further events or a timeout. If any events are ready to be processed, it returns a positive, non-zero value, and the events should be dispatched with <b>sd_event_dispatch()</b>. Otherwise, the event loop returned to its initial state and the next event loop iteration should be initiated by invoking <b>sd_event_prepare()</b> again.</p>
<p><b>sd_event_get_state()</b> may be used to determine the state the event loop is currently in. It returns one of the states described below.</p>
<p><b>sd_event_get_iteration()</b> may be used to determine the current iteration of the event loop. It returns an unsigned 64-bit integer containing a counter that increases monotonically with each iteration of the event loop, starting with 0. The counter is increased at the time of the <b>sd_event_prepare()</b> invocation.</p>
<p>All five functions take, as the first argument, the event loop object <i>event</i> that has been created with <b>sd_event_new()</b>. The timeout for <b>sd_event_wait()</b> is specified in <i>usec</i> in microseconds. <b>(uint64_t) -1</b> may be used to specify an infinite timeout.</p> <h2>STATE MACHINE</h2>
<p>The event loop knows the following states, that may be queried with <b>sd_event_get_state()</b>.</p>
<p><b>SD_EVENT_INITIAL</b></p>
<p>The initial state the event loop is in, before each event loop iteration. Use <b>sd_event_prepare()</b> to transition the event loop into the <b>SD_EVENT_ARMED</b> or <b>SD_EVENT_PENDING</b> states.</p><p>Added in version 229.</p> <p><b>SD_EVENT_PREPARING</b></p>
<p>An event source is currently being prepared, i.e. the preparation handler is currently being executed, as set with <b>sd_event_source_set_prepare</b>(3). This state is only seen in the event source preparation handler that is invoked from the <b>sd_event_prepare()</b> call and is immediately followed by <b>SD_EVENT_ARMED</b> or <b>SD_EVENT_PENDING</b>.</p><p>Added in version 229.</p> <p><b>SD_EVENT_ARMED</b></p>
<p><b>sd_event_prepare()</b> has been called and no event sources were ready to be dispatched. Use <b>sd_event_wait()</b> to wait for new events, and transition into <b>SD_EVENT_PENDING</b> or back into <b>SD_EVENT_INITIAL</b>.</p><p>Added in version 229.</p> <p><b>SD_EVENT_PENDING</b></p>
<p><b>sd_event_prepare()</b> or <b>sd_event_wait()</b> have been called and there were event sources with events pending. Use <b>sd_event_dispatch()</b> to dispatch the highest priority event source and transition back to <b>SD_EVENT_INITIAL</b>, or <b>SD_EVENT_FINISHED</b>.</p><p>Added in version 229.</p> <p><b>SD_EVENT_RUNNING</b></p>
<p>A regular event source is currently being dispatched. This state is only seen in the event source handler that is invoked from the <b>sd_event_dispatch()</b> call, and is immediately followed by <b>SD_EVENT_INITIAL</b> or <b>SD_EVENT_FINISHED</b> as soon the event source handler returns. Note that during dispatching of exit event sources the <b>SD_EVENT_EXITING</b> state is seen instead.</p><p>Added in version 229.</p> <p><b>SD_EVENT_EXITING</b></p>
<p>Similar to <b>SD_EVENT_RUNNING</b> but is the state in effect while dispatching exit event sources. It is followed by <b>SD_EVENT_INITIAL</b> or <b>SD_EVENT_FINISHED</b> as soon as the event handler returns.</p><p>Added in version 229.</p> <p><b>SD_EVENT_FINISHED</b></p>
<p>The event loop has exited. All exit event sources have run. If the event loop is in this state it serves no purpose anymore, and should be freed.</p><p>Added in version 229.</p> <p>A simplified flow chart of the states and the calls to transition between them is shown below. Note that <b>SD_EVENT_PREPARING</b>, <b>SD_EVENT_RUNNING</b> and <b>SD_EVENT_EXITING</b> are not shown here.</p>
 <pre>          INITIAL -&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---&lt;---\
             |                                                     |
             |                                                     ^
             |                                                     |
             v                 ret == 0                            |
      sd_event_prepare() &gt;---&gt;---&gt;---&gt;---&gt;- ARMED                  |
             |                                |                    ^
             | ret &gt; 0                        |                    |
             |                                |                    |
             v                                v          ret == 0  |
          PENDING &lt;---&lt;---&lt;---&lt;---&lt;---&lt; sd_event_wait() &gt;---&gt;---&gt;--+
             |           ret &gt; 0                                   ^
             |                                                     |
             |                                                     |
             v                                                     |
      sd_event_dispatch() &gt;---&gt;---&gt;---&gt;---&gt;---&gt;---&gt;---&gt;---&gt;---&gt;---&gt;/
             |                             ret &gt; 0
             | ret == 0
             |
             v
          FINISHED</pre> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code. In case of <b>sd_event_prepare()</b> and <b>sd_event_wait()</b>, a positive, non-zero return code indicates that events are ready to be processed and zero indicates that no events are ready. In case of <b>sd_event_dispatch()</b>, a positive, non-zero return code indicates that the event loop returned to its initial state and zero indicates the event loop has exited. <b>sd_event_get_state()</b> returns a positive or zero state on success.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>event</i> parameter is invalid or <b>NULL</b>.</p>
<p><b>-EBUSY</b></p>
<p>The event loop object is not in the right state.</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p>Other errors are possible, too.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_prepare()</b>, <b>sd_event_wait()</b>, <b>sd_event_dispatch()</b>, and <b>sd_event_get_state()</b> were added in version 221.</p>
<p><b>sd_event_get_iteration()</b> was added in version 231.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd_event_new</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_run</b>(3), <b>sd_event_get_fd</b>(3), <b>sd_event_source_set_prepare</b>(3)</p>
