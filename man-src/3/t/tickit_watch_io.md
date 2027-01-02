---
title: "tickit_watch_io(3)"
name: "tickit_watch_io"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_watch_io/"
description: "tickit_watch_io – invoke a callback when IO is possible"
---

<p>tickit_watch_io – invoke a callback when IO is possible</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef enum TickitIOCondition;
typedef struct {
  int fd;
  TickitIOCondition cond;
} TickitIOWatchInfo;
typedef int TickitCallbackFn(Tickit *t, TickitEventflags flags,
    void *info, void *user);
void *tickit_watch_io(Tickit *t, int fd, TickitIOCondition cond,
    TickitBindFlags flags, TickitCallbackFn *fn, void *user);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_watch_io</b>() registers a callback function to be invoked by the toplevel event loop when IO operations are possible on a given file descriptor. A registered callback will be invoked by a running call to <b>tickit_run</b>(3). The callback function will be invoked whenever the file descriptor is readable, writable, or in a hang-up condition, depending on the requested condition types. The <i>info</i> pointer will point to a structure containing the file descriptor and a bitmask of the IO operations currently possible.</p>
<p>The <i>cond</i> argument to <b>tickit_watch_io</b>() should be a bitmask of at least one of the following values:</p>
<dl> 
<dt><b>TICKIT_IO_IN</b></dt> 
<dd>The file descriptor is ready to perform an input operation, such as reading bytes.</dd> 
<dt><b>TICKIT_IO_OUT</b></dt> 
<dd>The file descriptor is ready to perform an output operation, such as writing bytes.</dd> 
<dt><b>TICKIT_IO_HUP</b></dt> 
<dd>The file descriptor is in a hang-up condition. Typically this means that a connection such as a socket or pipe has been closed by the peer.</dd>
</dl>
<p>When the callback function is invoked, the <i>info</i> struct will contain the file descriptor in the <i>fd</i> field, and the current IO conditions in the <i>cond</i> field. This may be one of the values given above, and in addition may also be one of the following:</p>
<dl> 
<dt><b>TICKIT_IO_ERR</b></dt> 
<dd>The file descriptor is in an error condition.</dd> 
<dt><b>TICKIT_IO_INVAL</b></dt> 
<dd>The file descriptor itself is invalid and does not represent an open file.</dd>
</dl>
<p>If registered with the <b>TICKIT_BIND_FIRST</b> flag, the callback will be inserted at the start of the queue, coming before others. If not, it is appended at the end.</p>
<p>If cancelled by <b>tickit_watch_cancel</b>(3) the callback function is invoked with just the <b>TICKIT_EV_UNBIND</b> flag if it had been registered with <b>TICKIT_BIND_UNBIND</b>.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_watch_io</b>() returns an opaque identifier pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_at_epoch</b>(3), <b>tickit_watch_later</b>(3), <b>tickit_watch_signal</b>(3), <b>tickit_watch_process</b>(3), <b>tickit_watch_cancel</b>(3), <b>tickit</b>(7)</p>
