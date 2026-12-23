---
title: "dup(3)"
name: "dup"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dup/"
description: "dup, dup2 – duplicate an open file descriptor"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>dup, dup2 – duplicate an open file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int dup(int fildes);
int dup2(int fildes, int fildes2);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>dup</i>() function provides an alternative interface to the service provided by <i>fcntl</i>() using the F_DUPFD command. The call <i>dup</i>(<i>fildes</i>) shall be equivalent to:</p>
 <pre>fcntl(fildes, F_DUPFD, 0);</pre> <p>The <i>dup2</i>() function shall cause the file descriptor <i>fildes2</i> to refer to the same open file description as the file descriptor <i>fildes</i> and to share any locks, and shall return <i>fildes2</i>. If <i>fildes2</i> is already a valid open file descriptor, it shall be closed first, unless <i>fildes</i> is equal to <i>fildes2</i> in which case <i>dup2</i>() shall return <i>fildes2</i> without closing it. If the close operation fails to close <i>fildes2</i>, <i>dup2</i>() shall return -1 without changing the open file description to which <i>fildes2</i> refers. If <i>fildes</i> is not a valid file descriptor, <i>dup2</i>() shall return -1 and shall not close <i>fildes2</i>. If <i>fildes2</i> is less than 0 or greater than or equal to {OPEN_MAX}, <i>dup2</i>() shall return -1 with <i>errno</i> set to <b>[EBADF]</b>.</p>
<p>Upon successful completion, if <i>fildes</i> is not equal to <i>fildes2</i>, the FD_CLOEXEC flag associated with <i>fildes2</i> shall be cleared. If <i>fildes</i> is equal to <i>fildes2</i>, the FD_CLOEXEC flag associated with <i>fildes2</i> shall not be changed.</p>
<p>If <i>fildes</i> refers to a typed memory object, the result of the <i>dup2</i>() function is unspecified.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion a non-negative integer, namely the file descriptor, shall be returned; otherwise, -1 shall be returned and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>dup</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid open file descriptor.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>All file descriptors available to the process are currently open.</dd>
</dl>
<p>The <i>dup2</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not a valid open file descriptor or the argument <i>fildes2</i> is negative or greater than or equal to {OPEN_MAX}.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>dup2</i>() function was interrupted by a signal.</dd>
</dl>
<p>The <i>dup2</i>() function may fail if:</p>
<dl> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while attempting to close <i>fildes2</i>.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Redirecting Standard Output to a File S</h3>
<p>The following example closes standard output for the current processes, re-assigns standard output to go to the file referenced by <i>pfd</i>, and closes the original file descriptor to clean up.</p>
 <pre>#include &lt;unistd.h&gt;
...
int pfd;
...
close(1);
dup(pfd);
close(pfd);
...</pre> <h3>Redirecting Error Messages</h3>
<p>The following example redirects messages from <i>stderr</i> to <i>stdout</i>.</p>
 <pre>#include &lt;unistd.h&gt;
...
dup2(1, 2);
...</pre> <h2>APPLICATION USAGE</h2>
<p>Implementations may use file descriptors that must be inherited into child processes for the child process to remain conforming, such as for message catalog or tracing purposes. Therefore, an application that calls <i>dup2</i>() with an arbitrary integer for <i>fildes2</i> risks non-conforming behavior, and <i>dup2</i>() can only portably be used to overwrite file descriptor values that the application has obtained through explicit actions, or for the three file descriptors corresponding to the standard file streams. In order to avoid a race condition of leaking an unintended file descriptor into a child process, an application should consider opening all file descriptors with the FD_CLOEXEC bit set unless the file descriptor is intended to be inherited across <i>exec</i>.</p> <h2>RATIONALE</h2>
<p>The <i>dup</i>() function is redundant. Its services are also provided by the <i>fcntl</i>() function. It has been included in this volume of POSIX.1‐2017 primarily for historical reasons, since many existing applications use it. On the other hand, the <i>dup2</i>() function provides unique services, as no other interface is able to atomically replace an existing file descriptor.</p>
<p>The <i>dup2</i>() function is not marked obsolescent because it presents a type-safe version of functionality provided in a type-unsafe version by <i>fcntl</i>(). It is used in the POSIX Ada binding.</p>
<p>The <i>dup2</i>() function is not intended for use in critical regions as a synchronization mechanism.</p>
<p>In the description of <b>[EBADF]</b>, the case of <i>fildes</i> being out of range is covered by the given case of <i>fildes</i> not being valid. The descriptions for <i>fildes</i> and <i>fildes2</i> are different because the only kind of invalidity that is relevant for <i>fildes2</i> is whether it is out of range; that is, it does not matter whether <i>fildes2</i> refers to an open file when the <i>dup2</i>() call is made.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>close</i>()</i>, <i><i>fcntl</i>()</i>, <i><i>open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
