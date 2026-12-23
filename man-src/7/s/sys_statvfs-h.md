---
title: "sys_statvfs.h(7)"
name: "sys_statvfs-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_statvfs-h/"
description: "sys/statvfs.h – VFS File System information structure"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/statvfs.h – VFS File System information structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/statvfs.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/statvfs.h&gt;</i> header shall define the <b>statvfs</b> structure, which shall include at least the following members:</p>
 <pre>unsigned long f_bsize    File system block size.
unsigned long f_frsize   Fundamental file system block size.
fsblkcnt_t    f_blocks   Total number of blocks on file system in units of <i>f_frsize.</i>
fsblkcnt_t    f_bfree    Total number of free blocks.
fsblkcnt_t    f_bavail   Number of free blocks available to
                         non-privileged process.
fsfilcnt_t    f_files    Total number of file serial numbers.
fsfilcnt_t    f_ffree    Total number of free file serial numbers.
fsfilcnt_t    f_favail   Number of file serial numbers available to
                         non-privileged process.
unsigned long f_fsid     File system ID.
unsigned long f_flag     Bit mask of <i>f_flag</i> values.
unsigned long f_namemax  Maximum filename length.</pre> <p>The <i>&lt;sys/statvfs.h&gt;</i> header shall define the <b>fsblkcnt_t</b> and <b>fsfilcnt_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/statvfs.h&gt;</i> header shall define the following symbolic constants for the <i>f_flag</i> member:</p>
<dl> 
<dt>ST_RDONLY</dt> 
<dd>Read-only file system.</dd> 
<dt>ST_NOSUID</dt> 
<dd>Does not support the semantics of the ST_ISUID and ST_ISGID file mode bits.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int fstatvfs(int, struct statvfs *);
int statvfs(const char *restrict, struct statvfs *restrict);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>fstatvfs</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
