---
title: "sd_event_source_get_inotify_path(3)"
name: "sd_event_source_get_inotify_path"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_event_source_get_inotify_path/"
description: "sd_event_add_inotify, sd_event_add_inotify_fd, sd_event_source_get_inotify_mask, sd_event_source_get_inotify_path, sd_event_inotify_handler_t – Add an \"inotify\" file system inode event source to an event loop"
---

<p>sd_event_add_inotify, sd_event_add_inotify_fd, sd_event_source_get_inotify_mask, sd_event_source_get_inotify_path, sd_event_inotify_handler_t – Add an &quot;inotify&quot; file system inode event source to an event loop</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-event.h&gt;
typedef struct sd_event_source sd_event_source;
typedef int (*sd_event_inotify_handler_t)(sd_event_source *s, const struct inotify_event *event, void *userdata);
int sd_event_add_inotify(sd_event *event, sd_event_source **source, const char *path, uint32_t mask, sd_event_inotify_handler_t handler, void *userdata);
int sd_event_add_inotify_fd(sd_event *event, sd_event_source **source, int fd, uint32_t mask, sd_event_inotify_handler_t handler, void *userdata);
int sd_event_source_get_inotify_mask(sd_event_source *source, uint32_t *ret);
int sd_event_source_get_inotify_path(sd_event_source *source, const char **ret);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_event_add_inotify()</b> adds a new <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) file system inode event source to an event loop. The event loop object is specified in the <i>event</i> parameter, the event source object is returned in the <i>source</i> parameter. The <i>path</i> parameter specifies the path of the file system inode to watch. The <i>mask</i> parameter specifies which types of inode events to watch specifically. It must contain an OR-ed combination of <b>IN_ACCESS</b>, <b>IN_ATTRIB</b>, <b>IN_CLOSE_WRITE</b>, ... flags. See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for further information.</p>
<p>The <i>handler</i> must reference a function to call when the inode changes or <b>NULL</b>. The handler function will be passed the <i>userdata</i> pointer, which may be chosen freely by the caller. The handler also receives a pointer to a struct inotify_event structure containing information about the inode event. The handler may return negative to signal an error (see below), other return values are ignored. If <i>handler</i> is <b>NULL</b>, a default handler that calls <b>sd_event_exit</b>(3) will be used.</p>
<p><b>sd_event_add_inotify_fd()</b> is identical to <b>sd_event_add_inotify()</b>, except that it takes a file descriptor to an inode (possibly an <b>O_PATH</b> one, but any other will do too) instead of a path in the file system.</p>
<p>If multiple event sources are installed for the same inode the backing inotify watch descriptor is automatically shared. The mask parameter may contain any flag defined by the inotify API, with the exception of <b>IN_MASK_ADD</b>.</p>
<p>The handler is enabled continuously (<b>SD_EVENT_ON</b>), but this may be changed with <b>sd_event_source_set_enabled</b>(3). Alternatively, the <b>IN_ONESHOT</b> mask flag may be used to request <b>SD_EVENT_ONESHOT</b> mode. If the handler function returns a negative error code, it will be disabled after the invocation, even if the <b>SD_EVENT_ON</b> mode was requested before.</p>
<p>As a special limitation the priority of inotify event sources may only be altered (see <b>sd_event_source_set_priority</b>(3)) in the time between creation of the event source object with <b>sd_event_add_inotify()</b> and the beginning of the next event loop iteration. Attempts of changing the priority any later will be refused. Consider freeing and allocating a new inotify event source to change the priority at that point.</p>
<p>To destroy an event source object use <b>sd_event_source_unref</b>(3), but note that the event source is only removed from the event loop when all references to the event source are dropped. To make sure an event source does not fire anymore, even when there's still a reference to it kept, consider disabling it with <b>sd_event_source_set_enabled</b>(3).</p>
<p>If the second parameter of <b>sd_event_add_inotify()</b> is passed as <b>NULL</b> no reference to the event source object is returned. In this case, the event source is considered &quot;floating&quot;, and will be destroyed implicitly when the event loop itself is destroyed.</p>
<p>If the <i>handler</i> parameter to <b>sd_event_add_inotify()</b> is <b>NULL</b>, and the event source fires, this will be considered a request to exit the event loop. In this case, the <i>userdata</i> parameter, cast to an integer, is passed as the exit code parameter to <b>sd_event_exit</b>(3).</p>
<p><b>sd_event_source_get_inotify_mask()</b> retrieves the configured inotify watch mask of an event source created previously with <b>sd_event_add_inotify()</b>. It takes the event source object as the <i>source</i> parameter and a pointer to a <b>uint32_t</b> variable to return the mask in.</p>
<p><b>sd_event_source_get_inotify_path()</b> retrieves the target path of the configured inotify watch of an event source created previously with <b>sd_event_add_inotify()</b>. It takes the event source object as the <i>source</i> parameter and a pointer to a <b>const char **</b> variable to return the path in. The caller must not free the returned path.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return 0 or a positive integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-ENOMEM</b></p>
<p>Not enough memory to allocate an object.</p>
<p><b>-EINVAL</b></p>
<p>An invalid argument has been passed. This includes specifying a mask with <b>IN_MASK_ADD</b> set.</p>
<p><b>-ESTALE</b></p>
<p>Returned by <b>sd_event_source_add_inotify()</b> or <b>sd_event_source_add_inotify_fd()</b> when the event loop is already terminated. Returned by <b>sd_event_source_get_inotify_path()</b> when no active inode data is assigned to the event source, e.g. when the event source is disabled.</p>
<p><b>-ECHILD</b></p>
<p>The event loop has been created in a different process, library or module instance.</p>
<p><b>-EDOM</b></p>
<p>The passed event source is not an inotify process event source.</p>
<p><b>-EBADF</b></p>
<p>The passed file descriptor is not valid.</p>
<p><b>-ENOSYS</b></p>
<p><b>sd_event_add_inotify_fd()</b> or <b>sd_event_source_get_inotify_path()</b> was called without /proc/ mounted.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. A simple program that uses inotify to monitor one or two directories</b></p>
 <pre>/* SPDX-License-Identifier: MIT-0 */
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/inotify.h&gt;
#include &lt;systemd/sd-event.h&gt;
#define _cleanup_(f) __attribute__((cleanup(f)))
static int inotify_handler(sd_event_source *source,
                           const struct inotify_event *event,
                           void *userdata) {
  const char *desc = NULL;
  sd_event_source_get_description(source, &amp;desc);
  if (event-&gt;mask &amp; IN_Q_OVERFLOW)
    printf(&quot;inotify-handler &lt;%s&gt;: overflow\n&quot;, desc);
  else if (event-&gt;mask &amp; IN_CREATE)
    printf(&quot;inotify-handler &lt;%s&gt;: create on %s\n&quot;, desc, event-&gt;name);
  else if (event-&gt;mask &amp; IN_DELETE)
    printf(&quot;inotify-handler &lt;%s&gt;: delete on %s\n&quot;, desc, event-&gt;name);
  else if (event-&gt;mask &amp; IN_MOVED_TO)
    printf(&quot;inotify-handler &lt;%s&gt;: moved-to on %s\n&quot;, desc, event-&gt;name);
  /* Terminate the program if an &quot;exit&quot; file appears */
  if ((event-&gt;mask &amp; (IN_CREATE|IN_MOVED_TO)) &amp;&amp;
      strcmp(event-&gt;name, &quot;exit&quot;) == 0)
    sd_event_exit(sd_event_source_get_event(source), 0);
  return 1;
}
int main(int argc, char **argv) {
  _cleanup_(sd_event_unrefp) sd_event *event = NULL;
  _cleanup_(sd_event_source_unrefp) sd_event_source *source1 = NULL, *source2 = NULL;
  const char *path1 = argc &gt; 1 ? argv[1] : &quot;/tmp&quot;;
  const char *path2 = argc &gt; 2 ? argv[2] : NULL;
  /* Note: failure handling is omitted for brevity */
  sd_event_default(&amp;event);
  sd_event_add_inotify(event, &amp;source1, path1,
                       IN_CREATE | IN_DELETE | IN_MODIFY | IN_MOVED_TO,
                       inotify_handler, NULL);
  if (path2)
    sd_event_add_inotify(event, &amp;source2, path2,
                         IN_CREATE | IN_DELETE | IN_MODIFY | IN_MOVED_TO,
                         inotify_handler, NULL);
  sd_event_loop(event);
  return 0;
}</pre> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_event_inotify_handler_t()</b>, <b>sd_event_add_inotify()</b>, and <b>sd_event_source_get_inotify_mask()</b> were added in version 239.</p>
<p><b>sd_event_add_inotify_fd()</b> was added in version 250.</p>
<p><b>sd_event_source_get_inotify_path()</b> was added in version 256.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-event</b>(3), <b>sd_event_new</b>(3), <b>sd_event_now</b>(3), <b>sd_event_add_io</b>(3), <b>sd_event_add_time</b>(3), <b>sd_event_add_signal</b>(3), <b>sd_event_add_defer</b>(3), <b>sd_event_add_child</b>(3), <b>sd_event_source_set_enabled</b>(3), <b>sd_event_source_set_priority</b>(3), <b>sd_event_source_set_userdata</b>(3), <b>sd_event_source_set_description</b>(3), <b>sd_event_source_set_floating</b>(3), <b><a href="/docs/linux/man/2-waitid/">waitid</a></b>(2)</p>
