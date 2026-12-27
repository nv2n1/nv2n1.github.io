---
title: "sd_event_loop(3)"
name: "sd_event_loop"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_loop/"
description: "sd_event_run, sd_event_loop – Run an event loop"
---

<p>sd_event_run, sd_event_loop – Run an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_run(sd_event *event, uint64_t usec);
int sd_event_loop(sd_event *event);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_run()</b> may be used to run a single iteration of the event loop specified in the <i>event</i> parameter. The function waits until an event to process is available, and dispatches the registered handler for it. The <i>usec</i> parameter specifies the maximum time (in microseconds) to wait for an event. Use <b>(uint64_t) -1</b> to specify an infinite timeout.</p>
<p><b>sd_event_loop()</b> invokes <b>sd_event_run()</b> in a loop, thus implementing the actual event loop. The call returns as soon as exiting was requested using <b>sd_event_exit</b>(3).</p>
<p>The event loop object <i>event</i> is created with <b>sd_event_new</b>(3). Events sources to wait for and their handlers may be registered with <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_post</b>(3) and <b>sd_event_add_exit</b>(3).</p>
<p>For low-level control of event loop execution, use <b>sd_event_prepare</b>(3), <b>sd_event_wait</b>(3) and <b>sd_event_dispatch</b>(3) which are wrapped by <b>sd_event_run()</b>. Along with <b>sd_event_get_fd</b>(3), these functions allow integration of an <b>sd-event</b>(3) event loop into foreign event loop implementations.</p> <h2>RETURN VALUE</h2>
<p>On failure, these functions return a negative errno-style error code. <b>sd_event_run()</b> returns a positive, non-zero integer if an event source was dispatched, and zero when the specified timeout hit before an event source has seen any event, and hence no event source was dispatched. <b>sd_event_loop()</b> returns the exit code specified when invoking <b>sd_event_exit()</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>event</i> parameter is invalid or <b>NULL</b>.</p>
<p><b>-EBUSY</b></p>
<p>The event loop object is not in the right state (see <b>sd_event_prepare</b>(3) for an explanation of possible states).</p>
<p><b>-ESTALE</b></p>
<p>The event loop is already terminated.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p>Other errors are possible, too.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_run()</b> and <b>sd_event_loop()</b> were added in version 220.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_exit</b>(3), <b>sd_event_get_fd</b>(3), <b>sd_event_wait</b>(3), <b>GLib Main Event Loop</b>[1]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GLib Main Event Loop</dd>
</dl>
<p>https://developer.gnome.org/glib/unstable/glib-The-Main-Event-Loop.html</p>
