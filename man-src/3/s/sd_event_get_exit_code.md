---
title: "sd_event_get_exit_code(3)"
name: "sd_event_get_exit_code"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_get_exit_code/"
description: "sd_event_exit, sd_event_get_exit_code – Ask the event loop to exit"
---

<p>sd_event_exit, sd_event_get_exit_code – Ask the event loop to exit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_exit(sd_event *event, int code);
int sd_event_get_exit_code(sd_event *event, int *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_exit()</b> requests the event loop specified in the <i>event</i> event loop object to exit. The <i>code</i> parameter may be any integer value and is returned as-is by <b>sd_event_loop</b>(3) after the last event loop iteration. It may also be queried using <b>sd_event_get_exit_code()</b>, see below.</p>
<p>When exiting is requested the event loop will stop listening for and dispatching regular event sources. Instead it will proceed with executing only event sources registered with <b>sd_event_add_exit</b>(3) in the order defined by their priority. After all exit event sources have been dispatched the event loop is terminated.</p>
<p>If <b>sd_event_exit()</b> is invoked a second time while the event loop is still processing exit event sources, the exit code stored in the event loop object is updated, but otherwise no further operation is executed.</p>
<p><b>sd_event_get_exit_code()</b> may be used to query the exit code passed to an earlier call of <b>sd_event_exit()</b>. The return parameter <i>ret</i> may be set to <b>NULL</b>, in order to simply check if <b>sd_event_exit()</b> has been called before (as <b>sd_event_get_exit_code()</b> fails with <b>-ENODATA</b> if that's not the case, see below).</p>
<p>While the full positive and negative integer ranges may be used for the exit code, care should be taken not pick exit codes that conflict with regular exit codes returned by <b>sd_event_loop()</b>, if these exit codes shall be distinguishable.</p>
<p>Note that for most event source types passing the callback pointer as <b>NULL</b> in the respective constructor call (i.e. in <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), ...) has the effect of <b>sd_event_exit()</b> being invoked once the event source triggers, with the specified userdata pointer cast to an integer as the exit code parameter. This is useful to automatically terminate an event loop after some condition, such as a timeout or reception of <b>SIGTERM</b> or similar. See the documentation for the respective constructor call for details.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_exit()</b> and <b>sd_event_get_exit_code()</b> return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The event loop object or error code pointer are invalid.</p>
<p><b>-ECHILD</b></p>
<p>The event loop was created in a different process, library or module instance.</p>
<p><b>-ESTALE</b></p>
<p>The event loop has exited already and all exit handlers are already processed.</p>
<p><b>-ENODATA</b></p>
<p>Returned by <b>sd_event_get_exit_code()</b> in case the event loop has not been requested to exit yet.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_exit()</b> and <b>sd_event_get_exit_code()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_exit</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_inotify</b>(3)</p>
