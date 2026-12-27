---
title: "sd_event_source_set_exit_on_failure(3)"
name: "sd_event_source_set_exit_on_failure"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_exit_on_failure/"
description: "sd_event_source_set_exit_on_failure, sd_event_source_get_exit_on_failure – Set or retrieve the exit-on-failure feature of event sources"
---

<p>sd_event_source_set_exit_on_failure, sd_event_source_get_exit_on_failure – Set or retrieve the exit-on-failure feature of event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_source_set_exit_on_failure(sd_event_source *source, int b);
int sd_event_source_get_exit_on_failure(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_exit_on_failure()</b> may be used to set/unset the exit-on-failure flag of the event source object specified as <i>source</i>. The flag defaults to off. If on and the callback function set for the event source returns a failure code (i.e. a negative value) the event loop is exited too, using the callback return code as the exit code for <b>sd_event_exit</b>(3). If off, the event source is disabled but the event loop continues to run. Setting this flag is useful for &quot;dominant&quot; event sources that define the purpose and reason for the event loop, and whose failure hence should propagate to the event loop itself — as opposed to &quot;auxiliary&quot; event sources whose failures should remain local and affect the event source, but not propagate further.</p>
<p><b>sd_event_source_get_exit_on_failure()</b> may be used to query the flag currently set for the event source object <i>source</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_exit_on_failure()</b> returns a non-negative integer. <b>sd_event_source_get_exit_on_failure()</b> returns 0 if the flag is off, &gt; 0 if the flag is on. On failure, both return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>source</i> is not a valid pointer to an sd_event_source object.</p><p>Added in version 247.</p> <p><b>-EDOM</b></p>
<p>The event source refers to an exit event source (as created with <b>sd_event_add_exit</b>(3)), for which this functionality is not supported.</p><p>Added in version 247.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_exit_on_failure()</b> and <b>sd_event_source_get_exit_on_failure()</b> were added in version 247.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3)</p>
