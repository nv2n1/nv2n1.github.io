---
title: "rmdir(3)"
name: "rmdir"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rmdir/"
description: "rmdir – remove a directory"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>rmdir – remove a directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int rmdir(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>rmdir</i>() function shall remove a directory whose name is given by <i>path</i>. The directory shall be removed only if it is an empty directory.</p>
<p>If the directory is the root directory or the current working directory of any process, it is unspecified whether the function succeeds, or whether it shall fail and set <i>errno</i> to <b>[EBUSY]</b>.</p>
<p>If <i>path</i> names a symbolic link, then <i>rmdir</i>() shall fail and set <i>errno</i> to <b>[ENOTDIR]</b>.</p>
<p>If the <i>path</i> argument refers to a path whose final component is either dot or dot-dot, <i>rmdir</i>() shall fail.</p>
<p>If the directory's link count becomes 0 and no process has the directory open, the space occupied by the directory shall be freed and the directory shall no longer be accessible. If one or more processes have the directory open when the last link is removed, the dot and dot-dot entries, if present, shall be removed before <i>rmdir</i>() returns and no new entries may be created in the directory, but the directory shall not be removed until all references to the directory are closed.</p>
<p>If the directory is not an empty directory, <i>rmdir</i>() shall fail and set <i>errno</i> to <b>[EEXIST]</b> or <b>[ENOTEMPTY]</b>.</p>
<p>Upon successful completion, <i>rmdir</i>() shall mark for update the last data modification and last file status change timestamps of the parent directory.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the function <i>rmdir</i>() shall return 0. Otherwise, -1 shall be returned, and <i>errno</i> set to indicate the error. If -1 is returned, the named directory shall not be changed.</p> <h2>ERRORS</h2>
<p>The <i>rmdir</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix, or write permission is denied on the parent directory of the directory to be removed.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>The directory to be removed is currently in use by the system or some process and the implementation considers this to be an error.</dd>
</dl>
<dl> 
<dt>[EEXIST] or [ENOTEMPTY]</dt> 
<dd>The <i>path</i> argument names a directory that is not an empty directory, or there are hard links to the directory other than dot or a single entry in dot-dot.</dd>
</dl>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>path</i> argument contains a last component that is dot.</dd> 
<dt><b>EIO</b></dt> 
<dd>A physical I/O error has occurred.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of <i>path</i> does not name an existing file, or the <i>path</i> argument names a nonexistent directory or points to an empty string.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of <i>path</i> names an existing file that is neither a directory nor a symbolic link to a directory.</dd>
</dl>
<dl> 
<dt>[EPERM] or [EACCES]</dt> 
<dd>The S_ISVTX flag is set on the directory containing the file referred to by the <i>path</i> argument and the process does not satisfy the criteria specified in the Base Definitions volume of POSIX.1‐2017, <i>Section 4.3</i>, <i>Directory Protection</i>.</dd>
</dl>
<dl> 
<dt><b>EROFS</b></dt> 
<dd>The directory entry to be removed resides on a read-only file system.</dd>
</dl>
<p>The <i>rmdir</i>() function may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a pathname exceeds {PATH_MAX}, or pathname resolution of a symbolic link produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Removing a Directory</h3>
<p>The following example shows how to remove a directory named <b>/home/cnd/mod1</b>.</p>
 <pre>#include &lt;unistd.h&gt;</pre>
<pre>int status;
...
status = rmdir(&quot;/home/cnd/mod1&quot;);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>rmdir</i>() and <i>rename</i>() functions originated in 4.2 BSD, and they used <b>[ENOTEMPTY]</b> for the condition when the directory to be removed does not exist or <i>new</i> already exists. When the 1984 /usr/group standard was published, it contained <b>[EEXIST]</b> instead. When these functions were adopted into System V, the 1984 /usr/group standard was used as a reference. Therefore, several existing applications and implementations support/use both forms, and no agreement could be reached on either value. All implementations are required to supply both <b>[EEXIST]</b> and <b>[ENOTEMPTY]</b> in <i>&lt;errno.h&gt;</i> with distinct values, so that applications can use both values in C-language <b>case</b> statements.</p>
<p>The meaning of deleting <i>pathname</i><b>/dot</b> is unclear, because the name of the file (directory) in the parent directory to be removed is not clear, particularly in the presence of multiple links to a directory.</p>
<p>The POSIX.1‐1990 standard was silent with regard to the behavior of <i>rmdir</i>() when there are multiple hard links to the directory being removed. The requirement to set <i>errno</i> to <b>[EEXIST]</b> or <b>[ENOTEMPTY]</b> clarifies the behavior in this case.</p>
<p>If the current working directory of the process is being removed, that should be an allowed error.</p>
<p>Virtually all existing implementations detect <b>[ENOTEMPTY]</b> or the case of dot-dot. The text in <i>Section 2.3</i>, <i>Error Numbers</i> about returning any one of the possible errors permits that behavior to continue. The <b>[ELOOP]</b> error may be returned if more than {SYMLOOP_MAX} symbolic links are encountered during resolution of the <i>path</i> argument.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.3</i>, <i>Error Numbers</i>, <i><i>mkdir</i>()</i>, <i><i>remove</i>()</i>, <i><i>rename</i>()</i>, <i><i>unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 4.3</i>, <i>Directory Protection</i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
