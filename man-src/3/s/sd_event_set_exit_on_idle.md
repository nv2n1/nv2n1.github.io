---
title: "sd_event_set_exit_on_idle(3)"
name: "sd_event_set_exit_on_idle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_set_exit_on_idle/"
description: "sd_event_set_exit_on_idle, sd_event_get_exit_on_idle – Enable event loop exit-on-idle support"
---

<p>sd_event_set_exit_on_idle, sd_event_get_exit_on_idle – Enable event loop exit-on-idle support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_set_exit_on_idle(sd_event *event, int b);
int sd_event_get_exit_on_idle(sd_event *event);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_set_exit_on_idle()</b> may be used to enable or disable the exit-on-idle support in the event loop object specified in the <i>event</i> parameter. If enabled, the event loop will exit with a zero exit code there are no more enabled (<b>SD_EVENT_ON</b>, <b>SD_EVENT_ONESHOT</b>), non-exit, non-post event sources.</p>
<p><b>sd_event_get_exit_on_idle()</b> may be used to determine whether exit-on-idle support was previously requested by a call to <b>sd_event_set_exit_on_idle()</b> with a true <i>b</i> parameter and successfully enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_set_exit_on_idle()</b> and <b>sd_event_get_exit_on_idle()</b> return a non-zero positive integer if the exit-on-idle support was successfully enabled. They return zero if the exit-on-idle support was explicitly disabled with a false <i>b</i> parameter. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EINVAL</b></p>
<p>The passed event loop object was invalid.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_set_exit_on_idle()</b> and <b>sd_event_get_exit_on_idle()</b> were added in version 259.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5)</p>
