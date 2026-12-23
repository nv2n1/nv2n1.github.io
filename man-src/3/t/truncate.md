---
title: "truncate(3)"
name: "truncate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-truncate/"
description: "truncate – truncate a file to a specified length"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>truncate – truncate a file to a specified length</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int truncate(const char *path, off_t length);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>truncate</i>() function shall cause the regular file named by <i>path</i> to have a size which shall be equal to <i>length</i> bytes.</p>
<p>If the file previously was larger than <i>length</i>, the extra data is discarded. If the file was previously shorter than <i>length</i>, its size is increased, and the extended area appears as if it were zero-filled.</p>
<p>The application shall ensure that the process has write permission for the file.</p>
<p>If the request would cause the file size to exceed the soft file size limit for the process, the request shall fail and the implementation shall generate the SIGXFSZ signal for the process.</p>
<p>The <i>truncate</i>() function shall not modify the file offset for any open file descriptions associated with the file. Upon successful completion, <i>truncate</i>() shall mark for update the last data modification and last file status change timestamps of the file, and the S_ISUID and S_ISGID bits of the file mode may be cleared.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>truncate</i>() shall return 0. Otherwise, -1 shall be returned, and <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>truncate</i>() function shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during execution.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>length</i> argument was less than 0.</dd> 
<dt><b>EFBIG</b> or <b>EINVAL</b></dt> 
<dd>The <i>length</i> argument was greater than the maximum file size.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while reading from or writing to a file system.</dd> 
<dt><b>EACCES</b></dt> 
<dd>A component of the path prefix denies search permission, or write permission is denied on the file.</dd> 
<dt><b>EISDIR</b></dt> 
<dd>The named file is a directory.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The named file resides on a read-only file system.</dd>
</dl>
<p>The <i>truncate</i>() function may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>open</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
