---
title: "umask(3)"
name: "umask"
section: "3"
letter: "u"
url: "/docs/linux/man/3-umask/"
description: "umask – set and get the file mode creation mask"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>umask – set and get the file mode creation mask</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
mode_t umask(mode_t cmask);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>umask</i>() function shall set the file mode creation mask of the process to <i>cmask</i> and return the previous value of the mask. Only the file permission bits of <i>cmask</i> (see <i>&lt;sys/stat.h&gt;</i>) are used; the meaning of the other bits is implementation-defined.</p>
<p>The file mode creation mask of the process is used to turn off permission bits in the <i>mode</i> argument supplied during calls to the following functions:</p>
<dl> 
<dt> *</dt> 
<dd><i>open</i>(), <i>openat</i>(), <i>creat</i>(), <i>mkdir</i>(), <i>mkdirat</i>(), <i>mkfifo</i>(), and <i>mkfifoat</i>()</dd> 
<dt> *</dt> 
<dd><i>mknod</i>(), <i>mknodat</i>()</dd> 
<dt> *</dt> 
<dd><i>mq_open</i>()</dd> 
<dt> *</dt> 
<dd><i>sem_open</i>()</dd>
</dl>
<p>Bit positions that are set in <i>cmask</i> are cleared in the mode of the created file.</p> <h2>RETURN VALUE</h2>
<p>The file permission bits in the value returned by <i>umask</i>() shall be the previous value of the file mode creation mask. The state of any other bits in that value is unspecified, except that a subsequent call to <i>umask</i>() with the returned value as <i>cmask</i> shall leave the state of the mask the same as its state before the first call, including any unspecified use of those bits.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Unsigned argument and return types for <i>umask</i>() were proposed. The return type and the argument were both changed to <b>mode_t</b>.</p>
<p>Historical implementations have made use of additional bits in <i>cmask</i> for their implementation-defined purposes. The addition of the text that the meaning of other bits of the field is implementation-defined permits these implementations to conform to this volume of POSIX.1‐2017.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>creat</i>()</i>, <i><i>exec</i></i>, <i><i>mkdir</i>()</i>, <i><i>mkfifo</i>()</i>, <i><i>mknod</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>open</i>()</i>, <i><i>sem_open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
