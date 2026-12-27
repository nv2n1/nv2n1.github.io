---
title: "sd_event_source_get_userdata(3)"
name: "sd_event_source_get_userdata"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_userdata/"
description: "sd_event_source_set_userdata, sd_event_source_get_userdata – Set or retrieve user data pointer of event sources"
---

<p>sd_event_source_set_userdata, sd_event_source_get_userdata – Set or retrieve user data pointer of event sources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
void* sd_event_source_set_userdata(sd_event_source *source, void *userdata);
void* sd_event_source_get_userdata(sd_event_source *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_source_set_userdata()</b> may be used to set an arbitrary user data pointer for the event source object specified as <i>source</i>. The user data pointer is usually specified when creating an event source object with calls such as <b>sd_event_add_io</b>(3) or <b>sd_event_add_time</b>(3), and may be updated with this call. The user data pointer is also passed to all handler callback functions associated with the event source. The <i>userdata</i> parameter specifies the new user data pointer to set, the function returns the previous user data pointer. Note that <b>NULL</b> is a valid user data pointer.</p>
<p><b>sd_event_source_get_userdata()</b> may be used to query the current user data pointer assigned to the event source object <i>source</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_source_set_userdata()</b> and <b>sd_event_source_get_userdata()</b> return the previously set user data pointer. On failure, they return <b>NULL</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_source_set_userdata()</b> and <b>sd_event_source_get_userdata()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_source_set_description</b>(3)</p>
