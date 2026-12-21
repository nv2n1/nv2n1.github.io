---

title: "inotify_init1(2)"
name: "inotify_init1"
section: "2"
letter: "i"
url: "/docs/linux/man/2-inotify_init1/"
description: "inotify_init, inotify_init1 – initialize an inotify instance"
---

<p>inotify_init, inotify_init1 – initialize an inotify instance</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/inotify.h&gt;
int inotify_init(void);
int inotify_init1(int flags);</code></pre><h2>DESCRIPTION</h2>
<p>For an overview of the inotify API, see <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).</p>
<p><b>inotify_init</b>() initializes a new inotify instance and returns a file descriptor associated with a new inotify event queue.</p>
<p>If <i>flags</i> is 0, then <b>inotify_init1</b>() is the same as <b>inotify_init</b>(). The following values can be bitwise ORed in <i>flags</i> to obtain different behavior:</p>
<dl> 
<dt><b>IN_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>IN_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, these system calls return a new file descriptor. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>(<b>inotify_init1</b>()) An invalid value was specified in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The user limit on the total number of inotify instances has been reached.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory is available.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>inotify_init</b>()</dt> 
<dd>Linux 2.6.13, glibc 2.4.</dd> 
<dt><b>inotify_init1</b>()</dt> 
<dd>Linux 2.6.27, glibc 2.9.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-inotify_add_watch/">inotify_add_watch</a></b>(2), <b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
