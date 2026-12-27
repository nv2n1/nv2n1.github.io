---
title: "sd_event_default(3)"
name: "sd_event_default"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_default/"
description: "sd_event_new, sd_event_default, sd_event_ref, sd_event_unref, sd_event_unrefp, sd_event_get_tid, sd_event – Acquire and release an event loop object"
---

<p>sd_event_new, sd_event_default, sd_event_ref, sd_event_unref, sd_event_unrefp, sd_event_get_tid, sd_event – Acquire and release an event loop object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event sd_event;
int sd_event_new(sd_event **event);
int sd_event_default(sd_event **event);
sd_event *sd_event_ref(sd_event *event);
sd_event *sd_event_unref(sd_event *event);
void sd_event_unrefp(sd_event **event);
int sd_event_get_tid(sd_event *event, pid_t *ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_new()</b> allocates a new event loop object. The event loop object is returned in the <i>event</i> parameter. After use, drop the returned reference with <b>sd_event_unref()</b>. When the last reference is dropped, the object is freed.</p>
<p><b>sd_event_default()</b> acquires a reference to the default event loop object of the calling thread, possibly allocating a new object if no default event loop object has been allocated yet for the thread. After use, drop the returned reference with <b>sd_event_unref()</b>. When the last reference is dropped, the event loop is freed. If this function is called while the object returned from a previous call from the same thread is still referenced, the same object is returned again, but the reference is increased by one. It is recommended to use this call instead of <b>sd_event_new()</b> in order to share event loop objects between various components that are dispatched in the same thread. All threads have exactly either zero or one default event loop objects associated, but never more.</p>
<p>After allocating an event loop object, add event sources to it with <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_post</b>(3) or <b>sd_event_add_exit</b>(3), and then execute the event loop using <b>sd_event_loop</b>(3).</p>
<p><b>sd_event_ref()</b> increases the reference count of the specified event loop object by one.</p>
<p><b>sd_event_unref()</b> decreases the reference count of the specified event loop object by one. If the count hits zero, the object is freed. Note that it is freed regardless of whether it is the default event loop object for a thread or not. This means that allocating an event loop with <b>sd_event_default()</b>, then releasing it, and then acquiring a new one with <b>sd_event_default()</b> will result in two distinct objects. Note that, in order to free an event loop object, all remaining event sources of the event loop also need to be freed as each keeps a reference to it.</p>
<p><b>sd_event_unrefp()</b> is similar to <b>sd_event_unref()</b> but takes a pointer to a pointer to an <b>sd_event</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as inline function. Use a declaration like the following, in order to allocate an event loop object that is freed automatically as the code block is left:</p>
 <pre>{
        __attribute__((cleanup(sd_event_unrefp))) sd_event *event = NULL;
        int r;
        ...
        r = sd_event_default(&amp;event);
        if (r &lt; 0) {
          errno = -r;
          fprintf(stderr, &quot;Failed to allocate event loop: %m\n&quot;);
        }
        ...
}</pre> <p><b>sd_event_ref()</b>, <b>sd_event_unref()</b> and <b>sd_event_unrefp()</b> execute no operation if the passed in event loop object is <b>NULL</b>.</p>
<p><b>sd_event_get_tid()</b> retrieves the thread identifier (&quot;TID&quot;) of the thread the specified event loop object is associated with. This call is only supported for event loops allocated with <b>sd_event_default()</b>, and returns the identifier for the thread the event loop is the default event loop of. See <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2) for more information on thread identifiers.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_new()</b>, <b>sd_event_default()</b> and <b>sd_event_get_tid()</b> return 0 or a positive integer. On failure, they return a negative errno-style error code. <b>sd_event_ref()</b> always returns a pointer to the event loop object passed in. <b>sd_event_unref()</b> always returns <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate the object.</p>
<p><b>-EMFILE</b></p>
<p>The maximum number of event loops has been allocated.</p>
<p><b>-ENXIO</b></p>
<p><b>sd_event_get_tid()</b> was invoked on an event loop object that was not allocated with <b>sd_event_default()</b>.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_new()</b>, <b>sd_event_default()</b>, <b>sd_event_ref()</b>, and <b>sd_event_unref()</b> were added in version 213.</p>
<p><b>sd_event_unrefp()</b> and <b>sd_event_get_tid()</b> were added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_add_inotify</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_run</b>(3), <b><a href="/docs/linux/man/2-gettid/">gettid</a></b>(2)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
