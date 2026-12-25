---
title: "F_NOTIFY(2)"
name: "f_notify"
section: "2"
letter: "f"
url: "/docs/linux/man/2-f_notify/"
description: "F_NOTIFY – file and directory change notification"
---

<p>F_NOTIFY – file and directory change notification</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;fcntl.h&gt;
int fcntl(int fd, F_NOTIFY, int arg);</code></pre><h2>DESCRIPTION</h2>
<p>Provide notification when the directory referred to by <i>fd</i> or any of the files that it contains is changed. The events to be notified are specified in <i>arg</i>, which is a bit mask specified by ORing together zero or more of the following bits:</p>
<dl> 
<dt><b>DN_ACCESS</b></dt> 
<dd>A file was accessed (<b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-pread/">pread</a></b>(2), <b><a href="/docs/linux/man/2-readv/">readv</a></b>(2), and similar)</dd> 
<dt><b>DN_MODIFY</b></dt> 
<dd>A file was modified (<b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/2-pwrite/">pwrite</a></b>(2), <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2), <b><a href="/docs/linux/man/2-truncate/">truncate</a></b>(2), <b><a href="/docs/linux/man/2-ftruncate/">ftruncate</a></b>(2), and similar).</dd> 
<dt><b>DN_CREATE</b></dt> 
<dd>A file was created (<b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/2-creat/">creat</a></b>(2), <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-mkdir/">mkdir</a></b>(2), <b><a href="/docs/linux/man/2-link/">link</a></b>(2), <b><a href="/docs/linux/man/2-symlink/">symlink</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) into this directory).</dd> 
<dt><b>DN_DELETE</b></dt> 
<dd>A file was unlinked (<b><a href="/docs/linux/man/2-unlink/">unlink</a></b>(2), <b><a href="/docs/linux/man/2-rename/">rename</a></b>(2) to another directory, <b><a href="/docs/linux/man/2-rmdir/">rmdir</a></b>(2)).</dd> 
<dt><b>DN_RENAME</b></dt> 
<dd>A file was renamed within this directory (<b><a href="/docs/linux/man/2-rename/">rename</a></b>(2)).</dd> 
<dt><b>DN_ATTRIB</b></dt> 
<dd>The attributes of a file were changed (<b><a href="/docs/linux/man/2-chown/">chown</a></b>(2), <b><a href="/docs/linux/man/2-chmod/">chmod</a></b>(2), <b><a href="/docs/linux/man/2-utime/">utime</a></b>(2), <b><a href="/docs/linux/man/2-utimensat/">utimensat</a></b>(2), and similar).</dd>
</dl>
<p>(In order to obtain these definitions, the <b>_GNU_SOURCE</b> feature test macro must be defined before including <i>any</i> header files.)</p>
<p>Directory notifications are normally &quot;one-shot&quot;, and the application must reregister to receive further notifications. Alternatively, if <b>DN_MULTISHOT</b> is included in <i>arg</i>, then notification will remain in effect until explicitly removed.</p>
<p>A series of <b>F_NOTIFY</b> requests is cumulative, with the events in <i>arg</i> being added to the set already monitored. To disable notification of all events, make an <b>F_NOTIFY</b> call specifying <i>arg</i> as 0.</p>
<p>Notification occurs via delivery of a signal. The default signal is <b>SIGIO</b>, but this can be changed using the <b>F_SETSIG</b> operation to <b>fcntl</b>(). (Note that <b>SIGIO</b> is one of the nonqueuing standard signals; switching to the use of a real-time signal means that multiple notifications can be queued to the process.) In the latter case, the signal handler receives a <i>siginfo_t</i> structure as its second argument (if the handler was established using <b>SA_SIGINFO</b>) and the <i>si_fd</i> field of this structure contains the file descriptor which generated the notification (useful when establishing notification on multiple directories).</p>
<p>Especially when using <b>DN_MULTISHOT</b>, a real time signal should be used for notification, so that multiple notifications can be queued.</p>
<p><b>NOTE:</b> New applications should use the <i>inotify</i> interface (available since Linux 2.6.13), which provides a much superior interface for obtaining notifications of filesystem events. See <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7).</p> <h2>RETURN VALUE</h2>
<p>Zero.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<dl> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>fd</i> does not refer to a directory.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)</p>
