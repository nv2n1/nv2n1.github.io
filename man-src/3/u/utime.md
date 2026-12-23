---
title: "utime(3)"
name: "utime"
section: "3"
letter: "u"
url: "/docs/linux/man/3-utime/"
description: "utime – set file access and modification times"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>utime – set file access and modification times</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utime.h&gt;
int utime(const char *path, const struct utimbuf *times);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>utime</i>() function shall set the access and modification times of the file named by the <i>path</i> argument.</p>
<p>If <i>times</i> is a null pointer, the access and modification times of the file shall be set to the current time. The effective user ID of the process shall match the owner of the file, or the process has write permission to the file or has appropriate privileges, to use <i>utime</i>() in this manner.</p>
<p>If <i>times</i> is not a null pointer, <i>times</i> shall be interpreted as a pointer to a <b>utimbuf</b> structure and the access and modification times shall be set to the values contained in the designated structure. Only a process with the effective user ID equal to the user ID of the file or a process with appropriate privileges may use <i>utime</i>() this way.</p>
<p>The <b>utimbuf</b> structure is defined in the <i>&lt;utime.h&gt;</i> header. The times in the structure <b>utimbuf</b> are measured in seconds since the Epoch.</p>
<p>Upon successful completion, the <i>utime</i>() function shall mark the last file status change timestamp for update; see <i>&lt;sys/stat.h&gt;</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, 0 shall be returned. Otherwise, -1 shall be returned and <i>errno</i> shall be set to indicate the error, and the file times shall not be affected.</p> <h2>ERRORS</h2>
<p>The <i>utime</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied by a component of the path prefix; or the <i>times</i> argument is a null pointer and the effective user ID of the process does not match the owner of the file, the process does not have write permission for the file, and the process does not have appropriate privileges.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory, or the <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters and the last pathname component names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <i>times</i> argument is not a null pointer and the effective user ID of the calling process does not match the owner of the file and the calling process does not have appropriate privileges.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The file system containing the file is read-only.</dd>
</dl>
<p>The <i>utime</i>() function may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Since the <b>utimbuf</b> structure only contains <b>time_t</b> variables and is not accurate to fractions of a second, applications should use the <i>utimensat</i>() function instead of the obsolescent <i>utime</i>() function.</p> <h2>RATIONALE</h2>
<p>The <i>actime</i> structure member must be present so that an application may set it, even though an implementation may ignore it and not change the last data access timestamp on the file. If an application intends to leave one of the times of a file unchanged while changing the other, it should use <i>stat</i>() or <i>fstat</i>() to retrieve the file's <i>st_atim</i> and <i>st_mtim</i> parameters, set <i>actime</i> and <i>modtime</i> in the buffer, and change one of them before making the <i>utime</i>() call.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>utime</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>fstat</i>()</i>, <i><i>fstatat</i>()</i>, <i><i>futimens</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;utime.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
