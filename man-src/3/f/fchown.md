---
title: "fchown(3)"
name: "fchown"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fchown/"
description: "fchown – change owner and group of a file"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fchown – change owner and group of a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int fchown(int fildes, uid_t owner, gid_t group);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>fchown</i>() function shall be equivalent to <i>chown</i>() except that the file whose owner and group are changed is specified by the file descriptor <i>fildes</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>fchown</i>() shall return 0. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>fchown</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fildes</i> argument is not an open file descriptor.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The effective user ID does not match the owner of the file or the process does not have appropriate privileges and _POSIX_CHOWN_RESTRICTED indicates that such privilege is required.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The file referred to by <i>fildes</i> resides on a read-only file system.</dd>
</dl>
<p>The <i>fchown</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The owner or group ID is not a value supported by the implementation. The <i>fildes</i> argument refers to a pipe or socket or an <i>fattach</i>()-ed STREAM and the implementation disallows execution of <i>fchown</i>() on a pipe.</dd> 
<dt><b>EIO</b></dt> 
<dd>A physical I/O error has occurred.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>fchown</i>() function was interrupted by a signal which was caught.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Changing the Current Owner of a File</h3>
<p>The following example shows how to change the owner of a file named <b>/home/cnd/mod1</b> to ``jones'' and the group to ``cnd''.</p>
<p>The numeric value for the user ID is obtained by extracting the user ID from the user database entry associated with ``jones''. Similarly, the numeric value for the group ID is obtained by extracting the group ID from the group database entry associated with ``cnd''. This example assumes the calling program has appropriate privileges.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;pwd.h&gt;
#include &lt;grp.h&gt;</pre>
<pre>struct passwd *pwd;
struct group  *grp;
int            fildes;
...
fildes = open(&quot;/home/cnd/mod1&quot;, O_RDWR);
pwd = getpwnam(&quot;jones&quot;);
grp = getgrnam(&quot;cnd&quot;);
fchown(fildes, pwd-&gt;pw_uid, grp-&gt;gr_gid);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chown</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
