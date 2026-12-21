---

title: "inotify_add_watch(2)"
name: "inotify_add_watch"
section: "2"
letter: "i"
url: "/docs/linux/man/2-inotify_add_watch/"
description: "inotify_add_watch – add a watch to an initialized inotify instance"
---

<p>inotify_add_watch – add a watch to an initialized inotify instance</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/inotify.h&gt;
int inotify_add_watch(int fd, const char *path, uint32_t mask);</code></pre><h2>DESCRIPTION</h2>
<p><b>inotify_add_watch</b>() adds a new watch, or modifies an existing watch, for the file whose location is specified in <i>path</i>; the caller must have read permission for this file. The <i>fd</i> argument is a file descriptor referring to the inotify instance whose watch list is to be modified. The events to be monitored for <i>path</i> are specified in the <i>mask</i> bit-mask argument. See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) for a description of the bits that can be set in <i>mask</i>.</p>
<p>A successful call to <b>inotify_add_watch</b>() returns a unique watch descriptor for this inotify instance, for the filesystem object (inode) that corresponds to <i>path</i>. If the filesystem object was not previously being watched by this inotify instance, then the watch descriptor is newly allocated. If the filesystem object was already being watched (perhaps via a different link to the same object), then the descriptor for the existing watch is returned.</p>
<p>The watch descriptor is returned by later <b><a href="/docs/linux/man/2-read/">read</a></b>(2)s from the inotify file descriptor. These reads fetch <i>inotify_event</i> structures (see <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)) indicating filesystem events; the watch descriptor inside this structure identifies the object for which the event occurred.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>inotify_add_watch</b>() returns a watch descriptor (a nonnegative integer). On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Read access to the given file is not permitted.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The given file descriptor is not valid.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>mask</i> contains <b>IN_MASK_CREATE</b> and <i>path</i> refers to a file already being watched by the same <i>fd</i>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i> points outside of the process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The given event mask contains no valid events; or <i>mask</i> contains both <b>IN_MASK_ADD</b> and <b>IN_MASK_CREATE</b>; or <i>fd</i> is not an inotify file descriptor.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>path</i> is too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A directory component in <i>path</i> does not exist or is a dangling symbolic link.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The user limit on the total number of inotify watches was reached or the kernel failed to allocate a needed resource.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>mask</i> contains <b>IN_ONLYDIR</b> and <i>path</i> is not a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.13.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-inotify_init/">inotify_init</a></b>(2), <b><a href="/docs/linux/man/2-inotify_rm_watch/">inotify_rm_watch</a></b>(2), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
