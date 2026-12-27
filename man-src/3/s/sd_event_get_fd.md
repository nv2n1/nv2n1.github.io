---
title: "sd_event_get_fd(3)"
name: "sd_event_get_fd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_get_fd/"
description: "sd_event_get_fd – Obtain a file descriptor to poll for event loop events"
---

<p>sd_event_get_fd – Obtain a file descriptor to poll for event loop events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
int sd_event_get_fd(sd_event *event);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_get_fd()</b> returns the file descriptor that an event loop object returned by the <b>sd_event_new</b>(3) function uses to wait for events. This file descriptor may itself be polled for <b>POLLIN</b>/<b>EPOLLIN</b> events. This makes it possible to embed an <b>sd-event</b>(3) event loop into another, possibly foreign, event loop.</p>
<p>The returned file descriptor refers to an <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7) object. It is recommended not to alter it by invoking <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2) on it, in order to avoid interference with the event loop's inner logic and assumptions.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_event_get_fd()</b> returns a non-negative file descriptor. On failure, it returns a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p><i>event</i> is not a valid pointer to an sd_event structure.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Integration in the GLib event loop</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdlib.h&gt;
#include &lt;glib.h&gt;
#include &lt;systemd/sd-event.h&gt;
typedef struct SDEventSource {
  GSource source;
  GPollFD pollfd;
  sd_event *event;
} SDEventSource;
static gboolean event_prepare(GSource *source, gint *timeout_) {
  sd_event *event = ((SDEventSource *) source)-&gt;event;
  /* GLib does not guarantee that check() is always called between two
   * consecutive prepare() invocations. For example, if another thread
   * attaches/removes a source with poll fds to this GMainContext while
   * the main thread is inside poll(), g_main_context_check_unlocked()
   * returns immediately without calling any source's check().
   *
   * If check() was skipped, the sd_event is still in SD_EVENT_ARMED
   * state.  Return FALSE to let the normal poll() -&gt; check() -&gt; dispatch()
   * path complete the cycle. */
  if (sd_event_get_state(event) == SD_EVENT_ARMED)
    return FALSE;
  return sd_event_prepare(event) &gt; 0;
}
static gboolean event_check(GSource *source) {
  return sd_event_wait(((SDEventSource *)source)-&gt;event, 0) &gt; 0;
}
static gboolean event_dispatch(GSource *source, GSourceFunc callback, gpointer user_data) {
  return sd_event_dispatch(((SDEventSource *)source)-&gt;event) &gt; 0;
}
static void event_finalize(GSource *source) {
  sd_event_unref(((SDEventSource *)source)-&gt;event);
}
static GSourceFuncs event_funcs = {
  .prepare = event_prepare,
  .check = event_check,
  .dispatch = event_dispatch,
  .finalize = event_finalize,
};
GSource *g_sd_event_create_source(sd_event *event) {
  SDEventSource *source;
  source = (SDEventSource *)g_source_new(&amp;event_funcs, sizeof(SDEventSource));
  source-&gt;event = sd_event_ref(event);
  source-&gt;pollfd.fd = sd_event_get_fd(event);
  source-&gt;pollfd.events = G_IO_IN | G_IO_HUP | G_IO_ERR;
  g_source_add_poll((GSource *)source, &amp;source-&gt;pollfd);
  return (GSource *)source;
}</pre> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_get_fd()</b> was added in version 217.</p> <h2>SEE ALSO</h2>
<p><b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_wait</b>(3), <b><a href="/docs/linux/man/2-epoll_ctl/">epoll_ctl</a></b>(2), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7)</p>
