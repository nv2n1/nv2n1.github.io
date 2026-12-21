---

title: "inotify_rm_watch(2)"
name: "inotify_rm_watch"
section: "2"
letter: "i"
url: "/docs/linux/man/2-inotify_rm_watch/"
description: "inotify_rm_watch – remove an existing watch from an inotify instance"
---

<p>inotify_rm_watch – remove an existing watch from an inotify instance</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/inotify.h&gt;
int inotify_rm_watch(int fd, int wd);</code></pre><h2>DESCRIPTION</h2>
<p><b>inotify_rm_watch</b>() removes the watch associated with the watch descriptor <i>wd</i> from the inotify instance associated with the file descriptor <i>fd</i>.</p>
<p>Removing a watch causes an <b>IN_IGNORED</b> event to be generated for this watch descriptor. (See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).)</p> <h2>RETURN VALUE</h2>
<p>On success, <b>inotify_rm_watch</b>() returns zero. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The watch descriptor <i>wd</i> is not valid; or <i>fd</i> is not an inotify file descriptor.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.13.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2), <b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
