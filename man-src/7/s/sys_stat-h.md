---
title: "sys_stat.h(7)"
name: "sys_stat-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_stat-h/"
description: "sys/stat.h – data returned by the stat() function"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/stat.h – data returned by the stat() function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/stat.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the structure of the data returned by the <i>fstat</i>(), <i>lstat</i>(), and <i>stat</i>() functions.</p>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the <b>stat</b> structure, which shall include at least the following members:</p>
 <pre>dev_t st_dev            Device ID of device containing file.
ino_t st_ino            File serial number.
mode_t st_mode          Mode of file (see below).
nlink_t st_nlink        Number of hard links to the file.
uid_t st_uid            User ID of file.
gid_t st_gid            Group ID of file.
dev_t st_rdev           Device ID (if file is character or block special).
off_t st_size           For regular files, the file size in bytes.
                        For symbolic links, the length in bytes of the
                        pathname contained in the symbolic link.
                        For a shared memory object, the length in bytes.
                        For a typed memory object, the length in bytes.
                        For other file types, the use of this field is
                        unspecified.
struct timespec st_atim Last data access timestamp.
struct timespec st_mtim Last data modification timestamp.
struct timespec st_ctim Last file status change timestamp.
blksize_t st_blksize    A file system-specific preferred I/O block size
                        for this object. In some file system types, this
                        may vary from file to file.
blkcnt_t st_blocks      Number of blocks allocated for this object.</pre> <p>The <i>st_ino</i> and <i>st_dev</i> fields taken together uniquely identify the file within the system.</p>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the <b>blkcnt_t</b>, <b>blksize_t</b>, <b>dev_t</b>, <b>ino_t</b>, <b>mode_t</b>, <b>nlink_t</b>, <b>uid_t</b>, <b>gid_t</b>, <b>off_t</b>, and <b>time_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the <b>timespec</b> structure as described in <i>&lt;time.h&gt;</i>. Times shall be given in seconds since the Epoch.</p>
<p>Which structure members have meaningful values depends on the type of file. For further information, see the descriptions of <i>fstat</i>(), <i>lstat</i>(), and <i>stat</i>() in the System Interfaces volume of POSIX.1‐2017.</p>
<p>For compatibility with earlier versions of this standard, the <i>st_atime</i> macro shall be defined with the value <i>st_atim.tv_sec</i>. Similarly, <i>st_ctime</i> and <i>st_mtime</i> shall be defined as macros with the values <i>st_ctim.tv_sec</i> and <i>st_mtim.tv_sec</i>, respectively. <br/>
</p>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the following symbolic constants for the file types encoded in type <b>mode_t</b>. The values shall be suitable for use in <b>#if</b> preprocessing directives:</p>
<dl> 
<dt>S_IFMT</dt> 
<dd>Type of file.</dd>
</dl> <dl> 
<dt>S_IFBLK</dt> 
<dd>Block special.</dd> 
<dt>S_IFCHR</dt> 
<dd>Character special.</dd> 
<dt>S_IFIFO</dt> 
<dd>FIFO special.</dd> 
<dt>S_IFREG</dt> 
<dd>Regular.</dd> 
<dt>S_IFDIR</dt> 
<dd>Directory.</dd> 
<dt>S_IFLNK</dt> 
<dd>Symbolic link.</dd> 
<dt>S_IFSOCK</dt> 
<dd>Socket.</dd>
</dl> <p>The <i>&lt;sys/stat.h&gt;</i> header shall define the following symbolic constants for the file mode bits encoded in type <b>mode_t</b>, with the indicated numeric values. These macros shall expand to an expression which has a type that allows them to be used, either singly or OR'ed together, as the third argument to <i>open</i>() without the need for a <b>mode_t</b> cast. The values shall be suitable for use in <b>#if</b> preprocessing directives.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Name</b></td> <td style="text-align: center; border-right-style: solid;"><b>Numeric Value</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXU</td> <td style="text-align: right; border-right-style: solid;">0700</td> <td>Read, write, execute/search by owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRUSR</td> <td style="text-align: right; border-right-style: solid;">0400</td> <td>Read permission, owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWUSR</td> <td style="text-align: right; border-right-style: solid;">0200</td> <td>Write permission, owner.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">S_IXUSR</td> <td style="text-align: right; border-right-style: solid;">0100</td> <td>Execute/search permission, owner.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXG</td> <td style="text-align: right; border-right-style: solid;">070</td> <td>Read, write, execute/search by group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRGRP</td> <td style="text-align: right; border-right-style: solid;">040</td> <td>Read permission, group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWGRP</td> <td style="text-align: right; border-right-style: solid;">020</td> <td>Write permission, group.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">S_IXGRP</td> <td style="text-align: right; border-right-style: solid;">010</td> <td>Execute/search permission, group.</td> </tr> <tr> <td style="border-right-style: solid;">S_IRWXO</td> <td style="text-align: right; border-right-style: solid;">07</td> <td>Read, write, execute/search by others.</td> </tr> <tr> <td style="border-right-style: solid;">S_IROTH</td> <td style="text-align: right; border-right-style: solid;">04</td> <td>Read permission, others.</td> </tr> <tr> <td style="border-right-style: solid;">S_IWOTH</td> <td style="text-align: right; border-right-style: solid;">02</td> <td>Write permission, others.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">S_IXOTH</td> <td style="text-align: right; border-right-style: solid;">01</td> <td>Execute/search permission, others.</td> </tr> <tr> <td style="border-right-style: solid;">S_ISUID</td> <td style="text-align: right; border-right-style: solid;">04000</td> <td>Set-user-ID on execution.</td> </tr> <tr> <td style="border-right-style: solid;">S_ISGID</td> <td style="text-align: right; border-right-style: solid;">02000</td> <td>Set-group-ID on execution.</td> </tr> <tr> <td style="border-right-style: solid;">S_ISVTX</td> <td style="text-align: right; border-right-style: solid;">01000</td> <td>On directories, restricted deletion flag.   </td> </tr>
</table>
<p>The following macros shall be provided to test whether a file is of the specified type. The value <i>m</i> supplied to the macros is the value of <i>st_mode</i> from a <b>stat</b> structure. The macro shall evaluate to a non-zero value if the test is true; 0 if the test is false.</p>
<dl> 
<dt>S_ISBLK(<i>m</i>)</dt> 
<dd>Test for a block special file.</dd> 
<dt>S_ISCHR(<i>m</i>)</dt> 
<dd>Test for a character special file.</dd> 
<dt>S_ISDIR(<i>m</i>)</dt> 
<dd>Test for a directory.</dd> 
<dt>S_ISFIFO(<i>m</i>)</dt> 
<dd>Test for a pipe or FIFO special file.</dd> 
<dt>S_ISREG(<i>m</i>)</dt> 
<dd>Test for a regular file.</dd> 
<dt>S_ISLNK(<i>m</i>)</dt> 
<dd>Test for a symbolic link.</dd> 
<dt>S_ISSOCK(<i>m</i>)</dt> 
<dd>Test for a socket.</dd>
</dl>
<p>The implementation may implement message queues, semaphores, or shared memory objects as distinct file types. The following macros shall be provided to test whether a file is of the specified type. The value of the <i>buf</i> argument supplied to the macros is a pointer to a <b>stat</b> structure. The macro shall evaluate to a non-zero value if the specified object is implemented as a distinct file type and the specified file type is contained in the <b>stat</b> structure referenced by <i>buf</i>. Otherwise, the macro shall evaluate to zero.</p>
<dl> 
<dt>S_TYPEISMQ(<i>buf</i>)</dt> 
<dd>Test for a message queue.</dd> 
<dt>S_TYPEISSEM(<i>buf</i>)</dt> 
<dd>Test for a semaphore.</dd> 
<dt>S_TYPEISSHM(<i>buf</i>)</dt> 
<dd>Test for a shared memory object.</dd>
</dl>
<p>The implementation may implement typed memory objects as distinct file types, and the following macro shall test whether a file is of the specified type. The value of the <i>buf</i> argument supplied to the macros is a pointer to a <b>stat</b> structure. The macro shall evaluate to a non-zero value if the specified object is implemented as a distinct file type and the specified file type is contained in the <b>stat</b> structure referenced by <i>buf</i>. Otherwise, the macro shall evaluate to zero.</p>
<dl> 
<dt>S_TYPEISTMO(<i>buf</i>)</dt> 
<dd>Test macro for a typed memory object.</dd>
</dl>
<p>The <i>&lt;sys/stat.h&gt;</i> header shall define the following symbolic constants as distinct integer values outside of the range [0,999999999], for use with the <i>futimens</i>() and <i>utimensat</i>() functions: UTIME_NOW UTIME_OMIT</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    chmod(const char *, mode_t);
int    fchmod(int, mode_t);
int    fchmodat(int, const char *, mode_t, int);
int    fstat(int, struct stat *);
int    fstatat(int, const char *restrict, struct stat *restrict, int);
int    futimens(int, const struct timespec [2]);
int    lstat(const char *restrict, struct stat *restrict);
int    mkdir(const char *, mode_t);
int    mkdirat(int, const char *, mode_t);
int    mkfifo(const char *, mode_t);
int    mkfifoat(int, const char *, mode_t);
int    mknod(const char *, mode_t, dev_t);
int    mknodat(int, const char *, mode_t, dev_t);
int    stat(const char *restrict, struct stat *restrict);
mode_t umask(mode_t);
int    utimensat(int, const char *, const struct timespec [2], int);</pre> <p>Inclusion of the <i>&lt;sys/stat.h&gt;</i> header may make visible all symbols from the <i>&lt;time.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Use of the macros is recommended for determining the type of a file.</p> <h2>RATIONALE</h2>
<p>A conforming C-language application must include <i>&lt;sys/stat.h&gt;</i> for functions that have arguments or return values of type <b>mode_t</b>, so that symbolic values for that type can be used. An alternative would be to require that these constants are also defined by including <i>&lt;sys/types.h&gt;</i>.</p>
<p>The S_ISUID and S_ISGID bits may be cleared on any write, not just on <i>open</i>(), as some historical implementations do.</p>
<p>System calls that update the time entry fields in the <b>stat</b> structure must be documented by the implementors. POSIX-conforming systems should not update the time entry fields for functions listed in the System Interfaces volume of POSIX.1‐2017 unless the standard requires that they do, except in the case of documented extensions to the standard.</p>
<p>Upon assignment, file timestamps are immediately converted to the resolution of the file system by truncation (i.e., the recorded time can be older than the actual time). For example, if the file system resolution is 1 microsecond, then a conforming <i>stat</i>() must always return an <i>st_mtim.tv_nsec</i> that is a multiple of 1000. Some older implementations returned higher-resolution timestamps while the <i>inode</i> information was cached, and then spontaneously truncated the <i>tv_nsec</i> fields when they were stored to and retrieved from disk, but this behavior does not conform.</p>
<p>Note that <i>st_dev</i> must be unique within a Local Area Network (LAN) in a ``system'' made up of multiple computers' file systems connected by a LAN.</p>
<p>Networked implementations of a POSIX-conforming system must guarantee that all files visible within the file tree (including parts of the tree that may be remotely mounted from other machines on the network) on each individual processor are uniquely identified by the combination of the <i>st_ino</i> and <i>st_dev</i> fields.</p>
<p>The unit for the <i>st_blocks</i> member of the <b>stat</b> structure is not defined within POSIX.1‐2008. In some implementations it is 512 bytes. It may differ on a file system basis. There is no correlation between values of the <i>st_blocks</i> and <i>st_blksize</i>, and the <i>f_bsize</i> (from <i>&lt;sys/statvfs.h&gt;</i>) structure members.</p>
<p>Traditionally, some implementations defined the multiplier for <i>st_blocks</i> in <i>&lt;sys/param.h&gt;</i> as the symbol DEV_BSIZE.</p>
<p>Some earlier versions of this standard did not specify values for the file mode bit macros. The expectation was that some implementors might choose to use a different encoding for these bits than the traditional one, and that new applications would use symbolic file modes instead of numeric. This version of the standard specifies the traditional encoding, in recognition that nearly 20 years after the first publication of this standard numeric file modes are still in widespread use by application developers, and that all conforming implementations still use the traditional encoding.</p> <h2>FUTURE DIRECTIONS</h2>
<p>No new S_IFMT symbolic names for the file type values of <b>mode_t</b> will be defined by POSIX.1‐2008; if new file types are required, they will only be testable through <i>S_ISxx</i>() or <i>S_TYPEISxxx</i>() macros instead.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_statvfs.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>chmod</i>()</i>, <i><i>fchmod</i>()</i>, <i><i>fstat</i>()</i>, <i><i>fstatat</i>()</i>, <i><i>futimens</i>()</i>, <i><i>mkdir</i>()</i>, <i><i>mkfifo</i>()</i>, <i><i>mknod</i>()</i>, <i><i>umask</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
