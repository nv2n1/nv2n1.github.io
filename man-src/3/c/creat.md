---
title: "creat(3)"
name: "creat"
section: "3"
letter: "c"
url: "/docs/linux/man/3-creat/"
description: "creat – create a new file or rewrite an existing one"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>creat – create a new file or rewrite an existing one</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
#include &lt;fcntl.h&gt;
int creat(const char *path, mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>creat</i>() function shall behave as if it is implemented as follows:</p>
 <pre>int creat(const char *path, mode_t mode)
{
    return open(path, O_WRONLY|O_CREAT|O_TRUNC, mode);
}</pre> <h2>RETURN VALUE</h2>
<p>Refer to <i><i>open</i>()</i>.</p> <h2>ERRORS</h2>
<p>Refer to <i><i>open</i>()</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Creating a File</h3>
<p>The following example creates the file <b>/tmp/file</b> with read and write permissions for the file owner and read permission for group and others. The resulting file descriptor is assigned to the <i>fd</i> variable.</p>
 <pre>#include &lt;fcntl.h&gt;
...
int fd;
mode_t mode = S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH;
char *pathname = &quot;/tmp/file&quot;;
...
fd = creat(pathname, mode);
...</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>creat</i>() function is redundant. Its services are also provided by the <i>open</i>() function. It has been included primarily for historical purposes since many existing applications depend on it. It is best considered a part of the C binding rather than a function that should be provided in other languages.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>mknod</i>()</i>, <i><i>open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
