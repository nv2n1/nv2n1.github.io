---
title: "sd_event_set_signal_exit(3)"
name: "sd_event_set_signal_exit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_set_signal_exit/"
description: "sd_event_set_signal_exit – Automatically leave event loop on SIGINT and SIGTERM"
---

<p>sd_event_set_signal_exit – Automatically leave event loop on <b>SIGINT</b> and <b>SIGTERM</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_set_signal_exit(sd_event *event, int b);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_set_signal_exit()</b> may be used to ensure the event loop terminates once a <b>SIGINT</b> or <b>SIGTERM</b> signal is received. It is a convenience wrapper around invocations of <b>sd_event_add_signal</b>(3) for both signals. The two signals are automatically added to the calling thread's signal mask (if a program is multi-threaded care should be taken to either invoke this function before the first thread is started or to manually block the two signals process-wide first).</p>
<p>If the parameter <i>b</i> is specified as true, the event loop will terminate on <b>SIGINT</b> and <b>SIGTERM</b>. If specified as false, it will no longer. When this functionality is turned off the calling thread's signal mask is restored to match the state before it was turned on, for the two signals. By default, the two signals are not handled by the event loop, and Linux' default signal handling for them is in effect.</p>
<p>It is customary for UNIX programs to exit on either of these two signals, hence it is typically a good idea to enable this functionality for the main event loop of a program.</p> <h2>RETURN VALUE</h2>
<p><b>sd_event_set_signal_exit()</b> returns a positive non-zero value when the setting was successfully changed. It returns a zero when the specified setting was already in effect. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p><p>Added in version 252.</p> <p><b>-EINVAL</b></p>
<p>The passed event loop object was invalid.</p><p>Added in version 252.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_set_signal_exit()</b> was added in version 252.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_add_signal</b>(3)</p>
