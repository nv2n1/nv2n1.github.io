---
title: "readlink(3)"
name: "readlink"
section: "3"
letter: "r"
url: "/docs/linux/man/3-readlink/"
description: "readlink, readlinkat – read the contents of a symbolic link"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>readlink, readlinkat – read the contents of a symbolic link</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
ssize_t readlink(const char *restrict path, char *restrict buf,
    size_t bufsize);
#include &lt;fcntl.h&gt;
ssize_t readlinkat(int fd, const char *restrict path,
    char *restrict buf, size_t bufsize);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>readlink</i>() function shall place the contents of the symbolic link referred to by <i>path</i> in the buffer <i>buf</i> which has size <i>bufsize</i>. If the number of bytes in the symbolic link is less than <i>bufsize</i>, the contents of the remainder of <i>buf</i> are unspecified. If the <i>buf</i> argument is not large enough to contain the link content, the first <i>bufsize</i> bytes shall be placed in <i>buf</i>.</p>
<p>If the value of <i>bufsize</i> is greater than {SSIZE_MAX}, the result is implementation-defined.</p>
<p>Upon successful completion, <i>readlink</i>() shall mark for update the last data access timestamp of the symbolic link.</p>
<p>The <i>readlinkat</i>() function shall be equivalent to the <i>readlink</i>() function except in the case where <i>path</i> specifies a relative path. In this case the symbolic link whose content is read is relative to the directory associated with the file descriptor <i>fd</i> instead of the current working directory. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>If <i>readlinkat</i>() is passed the special value AT_FDCWD in the <i>fd</i> parameter, the current working directory shall be used and the behavior shall be identical to a call to <i>readlink</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return the count of bytes placed in the buffer. Otherwise, these functions shall return a value of -1, leave the buffer unchanged, and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied for a component of the path prefix of <i>path</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>path</i> argument names a file that is not a symbolic link.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd>
</dl>
<p>The <i>readlinkat</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The access mode of the open file description associated with <i>fd</i> is not O_SEARCH and the permissions of the directory underlying <i>fd</i> do not permit directory searches.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>path</i> argument does not specify an absolute path and the <i>fd</i> argument is neither AT_FDCWD nor a valid file descriptor open for reading or searching.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The <i>path</i> argument is not an absolute path and <i>fd</i> is a file descriptor associated with a non-directory file.</dd>
</dl>
<p>These functions may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Reading the Name of a Symbolic Link</h3>
<p>The following example shows how to read the name of a symbolic link named <b>/modules/pass1</b>.</p>
 <pre>#include &lt;unistd.h&gt;</pre>
<pre>char buf[1024];
ssize_t len;
...
if ((len = readlink(&quot;/modules/pass1&quot;, buf, sizeof(buf)-1)) != -1)
    buf[len] = '\0';</pre> <h2>APPLICATION USAGE</h2>
<p>Conforming applications should not assume that the returned contents of the symbolic link are null-terminated.</p> <h2>RATIONALE</h2>
<p>The type associated with <i>bufsiz</i> is a <b>size_t</b> in order to be consistent with both the ISO C standard and the definition of <i>read</i>(). The behavior specified for <i>readlink</i>() when <i>bufsiz</i> is zero represents historical practice. For this case, the standard developers considered a change whereby <i>readlink</i>() would return the number of non-null bytes contained in the symbolic link with the buffer <i>buf</i> remaining unchanged; however, since the <b>stat</b> structure member <i>st_size</i> value can be used to determine the size of buffer necessary to contain the contents of the symbolic link as returned by <i>readlink</i>(), this proposal was rejected, and the historical practice retained.</p>
<p>The purpose of the <i>readlinkat</i>() function is to read the content of symbolic links in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to a call to <i>readlink</i>(), resulting in unspecified behavior. By opening a file descriptor for the target directory and using the <i>readlinkat</i>() function it can be guaranteed that the symbolic link read is located relative to the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>fstatat</i>()</i>, <i><i>symlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
