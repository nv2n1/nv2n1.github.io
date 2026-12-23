---
title: "fchmod(3)"
name: "fchmod"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fchmod/"
description: "fchmod – change mode of a file"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fchmod – change mode of a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int fchmod(int fildes, mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fchmod</i>() function shall be equivalent to <i>chmod</i>() except that the file whose permissions are changed is specified by the file descriptor <i>fildes</i>.</p>
<p>If <i>fildes</i> references a shared memory object, the <i>fchmod</i>() function need only affect the S_IRUSR, S_IWUSR, S_IRGRP, S_IWGRP, S_IROTH, and S_IWOTH file permission bits.</p>
<p>If <i>fildes</i> references a typed memory object, the behavior of <i>fchmod</i>() is unspecified.</p>
<p>If <i>fildes</i> refers to a socket, the behavior of <i>fchmod</i>() is unspecified.</p>
<p>If <i>fildes</i> refers to a STREAM (which is <i>fattach</i>()-ed into the file system name space) the call returns successfully, doing nothing.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>fchmod</i>() shall return 0. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>fchmod</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not an open file descriptor.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The effective user ID does not match the owner of the file and the process does not have appropriate privileges.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The file referred to by <i>fildes</i> resides on a read-only file system.</dd>
</dl>
<p>The <i>fchmod</i>() function may fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>The <i>fchmod</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>mode</i> argument is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>fildes</i> argument refers to a pipe and the implementation disallows execution of <i>fchmod</i>() on a pipe.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Changing the Current Permissions for a File</h3>
<p>The following example shows how to change the permissions for a file named <b>/home/cnd/mod1</b> so that the owner and group have read/write/execute permissions, but the world only has read/write permissions.</p>
 <pre>#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;</pre>
<pre>mode_t mode;
int    fildes;
...
fildes = open(&quot;/home/cnd/mod1&quot;, O_RDWR);
fchmod(fildes, S_IRWXU | S_IRWXG | S_IROTH | S_IWOTH);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chmod</i>()</i>, <i><i>chown</i>()</i>, <i><i>creat</i>()</i>, <i><i>fcntl</i>()</i>, <i><i>fstatat</i>()</i>, <i><i>fstatvfs</i>()</i>, <i><i>mknod</i>()</i>, <i><i>open</i>()</i>, <i><i>read</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_stat.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
