---
title: "sd_event_source_set_destroy_callback(3)"
name: "sd_event_source_set_destroy_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_set_destroy_callback/"
description: "sd_event_source_set_destroy_callback, sd_event_source_get_destroy_callback, sd_event_destroy_t – Define the callback function for resource cleanup"
---

<p>sd_event_source_set_destroy_callback, sd_event_source_get_destroy_callback, sd_event_destroy_t – Define the callback function for resource cleanup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef int (*sd_event_destroy_t)(void *userdata);
int sd_event_source_set_destroy_callback(sd_event_source *source, sd_event_destroy_t callback);
int sd_event_source_get_destroy_callback(sd_event_source *source, sd_event_destroy_t *callback);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_destroy_callback()</b> sets <i>callback</i> as the callback function to be called right before the event source object <i>source</i> is deallocated. The <i>userdata</i> pointer from the event source object will be passed as the <i>userdata</i> parameter. This pointer can be set by an argument to the constructor functions, see <b>sd_event_add_io</b>(3), or directly, see <b>sd_event_source_set_userdata</b>(3). This callback function is called even if <i>userdata</i> is <b>NULL</b>. Note that this callback is invoked at a time where the event source object itself is already invalidated, and executing operations or taking new references to the event source object is not permissible.</p>
<p><b>sd_event_source_get_destroy_callback()</b> returns the current callback for <i>source</i> in the <i>callback</i> parameter.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_destroy_callback()</b> returns 0 or a positive integer. On failure, it returns a negative errno-style error code.</p>
<p><b>sd_event_source_get_destroy_callback()</b> returns positive if the destroy callback function is set, 0 if not. On failure, returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The <i>source</i> parameter is <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_destroy_t()</b>, <b>sd_event_source_set_destroy_callback()</b>, and <b>sd_event_source_get_destroy_callback()</b> were added in version 239.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_userdata</b>(3)</p>
