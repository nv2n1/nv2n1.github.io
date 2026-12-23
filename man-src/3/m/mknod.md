---
title: "mknod(3)"
name: "mknod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mknod/"
description: "mknod, mknodat – make directory, special file, or regular file"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>mknod, mknodat – make directory, special file, or regular file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;
int mknod(const char *path, mode_t mode, dev_t dev);
#include &lt;fcntl.h&gt;
int mknodat(int fd, const char *path, mode_t mode, dev_t dev);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mknod</i>() function shall create a new file named by the pathname to which the argument <i>path</i> points.</p>
<p>The file type for <i>path</i> is OR'ed into the <i>mode</i> argument, and the application shall select one of the following symbolic constants:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Name</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">S_IFIFO</td> <td>FIFO-special</td> </tr> <tr> <td style="border-right-style: solid;">S_IFCHR</td> <td>Character-special (non-portable)</td> </tr> <tr> <td style="border-right-style: solid;">S_IFDIR</td> <td>Directory (non-portable)</td> </tr> <tr> <td style="border-right-style: solid;">S_IFBLK</td> <td>Block-special (non-portable)</td> </tr> <tr> <td style="border-right-style: solid;">S_IFREG</td> <td>Regular (non-portable)</td> </tr>
</table>
<p>The only portable use of <i>mknod</i>() is to create a FIFO-special file. If <i>mode</i> is not S_IFIFO or <i>dev</i> is not 0, the behavior of <i>mknod</i>() is unspecified.</p>
<p>The permissions for the new file are OR'ed into the <i>mode</i> argument, and may be selected from any combination of the following symbolic constants:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Name</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">S_ISUID</td> <td>Set user ID on execution.</td> </tr> <tr> <td style="border-right-style: solid;">S_ISGID</td> <td>Set group ID on execution.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXU</td> <td>Read, write, or execute (search) by owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRUSR</td> <td>Read by owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWUSR</td> <td>Write by owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IXUSR</td> <td>Execute (search) by owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXG</td> <td>Read, write, or execute (search) by group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRGRP</td> <td>Read by group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWGRP</td> <td>Write by group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IXGRP</td> <td>Execute (search) by group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXO</td> <td>Read, write, or execute (search) by others.</td> </tr> <tr> <td style="border-right-style: solid;">S_IROTH</td> <td>Read by others.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWOTH</td> <td>Write by others.</td> </tr> <tr> <td style="border-right-style: solid;">S_IXOTH</td> <td>Execute (search) by others.</td> </tr> <tr> <td style="border-right-style: solid;">S_ISVTX</td> <td>On directories, restricted deletion flag.</td> </tr>
</table>
<p>The user ID of the file shall be initialized to the effective user ID of the process. The group ID of the file shall be initialized to either the effective group ID of the process or the group ID of the parent directory. Implementations shall provide a way to initialize the file's group ID to the group ID of the parent directory. Implementations may, but need not, provide an implementation-defined way to initialize the file's group ID to the effective group ID of the calling process. The owner, group, and other permission bits of <i>mode</i> shall be modified by the file mode creation mask of the process. The <i>mknod</i>() function shall clear each bit whose corresponding bit in the file mode creation mask of the process is set.</p>
<p>If <i>path</i> names a symbolic link, <i>mknod</i>() shall fail and set <i>errno</i> to <b>[EEXIST]</b>.</p>
<p>Upon successful completion, <i>mknod</i>() shall mark for update the last data access, last data modification, and last file status change timestamps of the file. Also, the last data modification and last file status change timestamps of the directory that contains the new entry shall be marked for update.</p>
<p>Only a process with appropriate privileges may invoke <i>mknod</i>() for file types other than FIFO-special.</p>
<p>The <i>mknodat</i>() function shall be equivalent to the <i>mknod</i>() function except in the case where <i>path</i> specifies a relative path. In this case the newly created directory, special file, or regular file is located relative to the directory associated with the file descriptor <i>fd</i> instead of the current working directory. If the access mode of the open file description associated with the file descriptor is not O_SEARCH, the function shall check whether directory searches are permitted using the current permissions of the directory underlying the file descriptor. If the access mode is O_SEARCH, the function shall not perform the check.</p>
<p>If <i>mknodat</i>() is passed the special value AT_FDCWD in the <i>fd</i> parameter, the current working directory shall be used and the behavior shall be identical to a call to <i>mknod</i>().</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return 0. Otherwise, these functions shall return -1 and set <i>errno</i> to indicate the error. If -1 is returned, the new file shall not be created.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A component of the path prefix denies search permission, or write permission is denied on the parent directory.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The named file exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument exists.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error occurred while accessing the file system.</dd> 
<dt><b>ELOOP</b></dt> 
<dd>A loop exists in symbolic links encountered during resolution of the <i>path</i> argument.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The length of a component of a pathname is longer than {NAME_MAX}.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A component of the path prefix of <i>path</i> does not name an existing file or <i>path</i> is an empty string.</dd> 
<dt><b>ENOENT</b> or <b>ENOTDIR</b></dt> 
<dd>The <i>path</i> argument contains at least one non-&lt;slash&gt; character and ends with one or more trailing &lt;slash&gt; characters. If <i>path</i> without the trailing &lt;slash&gt; characters would name an existing file, an <b>[ENOENT]</b> error shall not occur.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>The directory that would contain the new file cannot be extended or the file system is out of file allocation resources.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>A component of the path prefix names an existing file that is neither a directory nor a symbolic link to a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The invoking process does not have appropriate privileges and the file type is not FIFO-special.</dd> 
<dt><b>EROFS</b></dt> 
<dd>The directory in which the file is to be created is located on a read-only file system.</dd>
</dl>
<p>The <i>mknodat</i>() function shall fail if:</p>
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
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Creating a FIFO Special File</h3>
<p>The following example shows how to create a FIFO special file named <b>/home/cnd/mod_done</b>, with read/write permissions for owner, and with read permissions for group and others.</p>
 <pre>#include &lt;sys/types.h&gt;
#include &lt;sys/stat.h&gt;</pre>
<pre>dev_t dev;
int   status;
...
status  = mknod(&quot;/home/cnd/mod_done&quot;, S_IFIFO | S_IWUSR |
    S_IRUSR | S_IRGRP | S_IROTH, dev);</pre> <h2>APPLICATION USAGE</h2>
<p>The <i>mkfifo</i>() function is preferred over this function for making FIFO special files.</p> <h2>RATIONALE</h2>
<p>The POSIX.1‐1990 standard required that the group ID of a newly created file be set to the group ID of its parent directory or to the effective group ID of the creating process. FIPS 151‐2 required that implementations provide a way to have the group ID be set to the group ID of the containing directory, but did not prohibit implementations also supporting a way to set the group ID to the effective group ID of the creating process. Conforming applications should not assume which group ID will be used. If it matters, an application can use <i>chown</i>() to set the group ID after the file is created, or determine under what conditions the implementation will set the desired group ID.</p>
<p>The purpose of the <i>mknodat</i>() function is to create directories, special files, or regular files in directories other than the current working directory without exposure to race conditions. Any part of the path of a file could be changed in parallel to a call to <i>mknod</i>(), resulting in unspecified behavior. By opening a file descriptor for the target directory and using the <i>mknodat</i>() function it can be guaranteed that the newly created directory, special file, or regular file is located relative to the desired directory.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><i>chmod</i>()</i>, <i><i>creat</i>()</i>, <i><i>exec</i></i>, <i><i>fstatat</i>()</i>, <i><i>mkdir</i>()</i>, <i><i>mkfifo</i>()</i>, <i><i>open</i>()</i>, <i><i>umask</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;fcntl.h&gt;</b></i>, <i><b>&lt;sys_stat.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
