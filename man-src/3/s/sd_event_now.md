---
title: "sd_event_now(3)"
name: "sd_event_now"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_now/"
description: "sd_event_now – Retrieve current event loop iteration timestamp"
---

<p>sd_event_now – Retrieve current event loop iteration timestamp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_now(sd_event *event, clockid_t clock, uint64_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_now()</b> returns the time when the most recent event loop iteration began. A timestamp is taken right after returning from the event sleep, and before dispatching any event sources. The <i>event</i> parameter specifies the event loop object to retrieve the timestamp from. The <i>clock</i> parameter specifies the clock to retrieve the timestamp for, and is one of <b>CLOCK_REALTIME</b> (or equivalently <b>CLOCK_REALTIME_ALARM</b>), <b>CLOCK_MONOTONIC</b>, or <b>CLOCK_BOOTTIME</b> (or equivalently <b>CLOCK_BOOTTIME_ALARM</b>), see <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for more information on the various clocks. The retrieved timestamp is stored in the <i>ret</i> parameter, in μs since the clock's epoch. If this function is invoked before the first event loop iteration, the current time is returned, as reported by <b>clock_gettime()</b>. To distinguish this case from a regular invocation the return value will be positive, and zero when the returned timestamp refers to an actual event loop iteration.</p> <h2>RETURN VALUE</h2>
<p>If the first event loop iteration has not run yet <b>sd_event_now()</b> writes current time to <i>ret</i> and returns a positive return value. Otherwise, it will write the requested timestamp to <i>ret</i> and return 0. On failure, the call returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned values may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An invalid parameter was passed.</p>
<p><b>-EOPNOTSUPP</b></p>
<p>Unsupported clock type.</p>
<p><b>-ECHILD</b></p>
<p>The event loop object was created in a different process, library or module instance.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_now()</b> was added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_time</b>(3), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p>
