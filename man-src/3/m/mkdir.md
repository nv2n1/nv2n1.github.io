---
title: "mkdir(3)"
name: "mkdir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdir/"
description: "mkdir, mkdirat – make a directory"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mkdir, mkdirat – make a directory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int mkdir(const char *path, mode_t mode);
#include &lt;fcntl.h&gt;
int mkdirat(int fd, const char *path, mode_t mode);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mkdir</i>() function shall create a new directory with name <i>path</i>. The file permission bits of the new directory shall be initialized from <i>mode</i>. These file permission bits of the <i>mode</i> argument shall be modified by the process' file creation mask.</p>
<p>When bits in <i>mode</i> other than the file permission bits are set, the meaning of these additional bits is implementation-defined.</p>
<p>The directory's user ID shall be set to the process' effective user ID. The directory's group ID shall be set to the group ID of the parent directory or to the effective group ID of the process. Implementations shall provide a way to initialize the directory's group ID to the group ID of the parent directory. Implementations may, but need not, provide an implementation-defined way to initialize the directory's group ID to the effective group ID of the calling process.</p>
<p>The newly created directory shall be an empty directory.</p>
<p>If <i>path</i> names a symbolic link, <i>mkdir</i>() shall fail and set <i>errno</i> to <b>[EEXIST]</b>.</p>
<p>Upon successful completion, <i>mkdir</i>() shall mark for update the last data access, last data modification, and last file status change timestamps of the directory. Also, the last data modification and last file status change timestamps of the directory that contains the new entry shall be marked for update.</p>
<p>The <i>mkdirat</i>() function shall be equivalent to the <i>mkdir</i>() function except in the case where <i>path</i> specifies a relative path. In this case the newly created directory is created relative to the directory associated with the file descriptor <i>fd</i> instead of the current working directory. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>If <i>mkdirat</i>() is passed the special value AT_FDCWD in the <i>fd</i> parameter, the current working directory shall be used and the behavior shall be identical to a call to <i>mkdir</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return 0. Otherwise, these functions shall return -1 and set <i>errno</i> to indicate the error. If -1 is returned, no directory shall be created.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Search permission is denied on a component of the path prefix, or write permission is denied on the parent directory of the directory to be created.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The named file exists.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>EMLINK</b></dt> 
<dd>The link count of the parent directory would exceed {LINK_MAX}.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the path prefix specified by <i>path</i> does not name an existing directory or <i>path</i> is an empty string.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The file system does not contain enough space to hold the contents of the new directory or to extend the parent directory of the new directory.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The parent directory resides on a read-only file system.</dd>
</dl>
<p>In addition, the <i>mkdirat</i>() function shall fail if:</p>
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
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Creating a Directory</h3>
<p>The following example shows how to create a directory named <b>/home/cnd/mod1</b>, with read/write/search permissions for owner and group, and with read/search permissions for others.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;</pre>
<pre>int status;
...
status = mkdir(&quot;/home/cnd/mod1&quot;, S_IRWXU | S_IRWXG | S_IROTH | S_IXOTH);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>The <i>mkdir</i>() function originated in 4.2 BSD and was added to System V in Release 3.0.</p>
<p>4.3 BSD detects <b>[ENAMETOOLONG]</b>.</p>
<p>The POSIX.1‐1990 standard required that the group ID of a newly created directory be set to the group ID of its parent directory or to the effective group ID of the creating process. FIPS 151‐2 required that implementations provide a way to have the group ID be set to the group ID of the containing directory, but did not prohibit implementations also supporting a way to set the group ID to the effective group ID of the creating process. Conforming applications should not assume which group ID will be used. If it matters, an application can use <i>chown</i>() to set the group ID after the directory is created, or determine under what conditions the implementation will set the desired group ID.</p>
<p>The purpose of the <i>mkdirat</i>() function is to create a directory in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to the call to <i>mkdir</i>(), resulting in unspecified behavior. By opening a file descriptor for the target directory and using the <i>mkdirat</i>() function it can be guaranteed that the newly created directory is located relative to the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chmod</i>()</i>, <i><i>mkdtemp</i>()</i>, <i><i>mknod</i>()</i>, <i><i>umask</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;sys_stat.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
