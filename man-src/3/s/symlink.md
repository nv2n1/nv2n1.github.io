---
title: "symlink(3)"
name: "symlink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-symlink/"
description: "symlink, symlinkat – make a symbolic link"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>symlink, symlinkat – make a symbolic link</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int symlink(const char *path1, const char *path2);
#include &lt;fcntl.h&gt;
int symlinkat(const char *path1, int fd, const char *path2);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>symlink</i>() function shall create a symbolic link called <i>path2</i> that contains the string pointed to by <i>path1</i> (<i>path2</i> is the name of the symbolic link created, <i>path1</i> is the string contained in the symbolic link).</p>
<p>The string pointed to by <i>path1</i> shall be treated only as a string and shall not be validated as a pathname.</p>
<p>If the <i>symlink</i>() function fails for any reason other than <b>[EIO]</b>, any file named by <i>path2</i> shall be unaffected.</p>
<p>If <i>path2</i> names a symbolic link, <i>symlink</i>() shall fail and set <i>errno</i> to <b>[EEXIST]</b>.</p>
<p>The symbolic link's user ID shall be set to the process' effective user ID. The symbolic link's group ID shall be set to the group ID of the parent directory or to the effective group ID of the process. Implementations shall provide a way to initialize the symbolic link's group ID to the group ID of the parent directory. Implementations may, but need not, provide an implementation-defined way to initialize the symbolic link's group ID to the effective group ID of the calling process.</p>
<p>The values of the file mode bits for the created symbolic link are unspecified. All interfaces specified by POSIX.1‐2008 shall behave as if the contents of symbolic links can always be read, except that the value of the file mode bits returned in the <i>st_mode</i> field of the <b>stat</b> structure is unspecified.</p>
<p>Upon successful completion, <i>symlink</i>() shall mark for update the last data access, last data modification, and last file status change timestamps of the symbolic link. Also, the last data modification and last file status change timestamps of the directory that contains the new entry shall be marked for update.</p>
<p>The <i>symlinkat</i>() function shall be equivalent to the <i>symlink</i>() function except in the case where <i>path2</i> specifies a relative path. In this case the symbolic link is created relative to the directory associated with the file descriptor <i>fd</i> instead of the current working directory. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>If <i>symlinkat</i>() is passed the special value AT_FDCWD in the <i>fd</i> parameter, the current working directory shall be used and the behavior shall be identical to a call to <i>symlink</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return 0. Otherwise, these functions shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Write permission is denied in the directory where the symbolic link is being created, or search permission is denied for a component of the path prefix of <i>path2</i>.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The <i>path2</i> argument names an existing file.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurs while reading from or writing to the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path2</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of the pathname specified by the <i>path2</i> argument is longer than {NAME_MAX} or the length of the <i>path1</i> argument is longer than {SYMLINK_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the path prefix of <i>path2</i> does not name an existing file or <i>path2</i> is an empty string.</dd> 
<dt><b>ENOENT</b> or <b>ENOTDIR</b></dt> 
<dd>The <i>path2</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters. If <i>path2</i> without the trailing &lt;slash&gt; characters would name an existing file, an <b>[ENOENT]</b> error shall not occur.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The directory in which the entry for the new symbolic link is being placed cannot be extended because no space is left on the file system containing the directory, or the new symbolic link cannot be created because no space is left on the file system which shall contain the link, or the file system is out of file-allocation resources.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix of <i>path2</i> names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The new symbolic link would reside on a read-only file system.</dd>
</dl>
<p>The <i>symlinkat</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The access mode of the open file description associated with <i>fd</i> is not O_SEARCH and the permissions of the directory underlying <i>fd</i> do not permit directory searches.</dd> 
<dt><b>EBADF</b></dt> 
<dd>The <i>path2</i> argument does not specify an absolute path and the <i>fd</i> argument is neither AT_FDCWD nor a valid file descriptor open for reading or searching.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The <i>path2</i> argument is not an absolute path and <i>fd</i> is a file descriptor associated with a non-directory file.</dd>
</dl>
<p>These functions may fail if:</p>
<dl> 
<dt><b>ELOOP</b></dt> 
<dd>More than {SYMLOOP_MAX} symbolic links were encountered during resolution of the <i>path2</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of the <i>path2</i> argument exceeds {PATH_MAX} or pathname resolution of a symbolic link in the <i>path2</i> argument produced an intermediate result with a length that exceeds {PATH_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>Like a hard link, a symbolic link allows a file to have multiple logical names. The presence of a hard link guarantees the existence of a file, even after the original name has been removed. A symbolic link provides no such assurance; in fact, the file named by the <i>path1</i> argument need not exist when the link is created. A symbolic link can cross file system boundaries.</p>
<p>Normal permission checks are made on each component of the symbolic link pathname during its resolution.</p> <h2>RATIONALE</h2>
<p>The purpose of the <i>symlinkat</i>() function is to create symbolic links in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to a call to <i>symlink</i>(), resulting in unspecified behavior. By opening a file descriptor for the target directory and using the <i>symlinkat</i>() function it can be guaranteed that the created symbolic link is located relative to the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>fdopendir</i>()</i>, <i><i>fstatat</i>()</i>, <i><i>lchown</i>()</i>, <i><i>link</i>()</i>, <i><i>open</i>()</i>, <i><i>readlink</i>()</i>, <i><i>rename</i>()</i>, <i><i>unlink</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;unistd.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
