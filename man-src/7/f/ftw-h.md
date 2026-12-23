---
title: "ftw.h(7)"
name: "ftw-h"
section: "7"
letter: "f"
url: "/docs/linux/man/7-ftw-h/"
description: "ftw.h – file tree traversal"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ftw.h – file tree traversal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ftw.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;ftw.h&gt;</i> header shall define the <b>FTW</b> structure, which shall include at least the following members:</p>
 <pre>int  base
int  level</pre> <p>The <i>&lt;ftw.h&gt;</i> header shall define the following symbolic constants for use as values of the third argument to the application-supplied function that is passed as the second argument to <i>ftw</i>() and <i>nftw</i>():</p>
<dl> 
<dt>FTW_F</dt> 
<dd>Non-directory file.</dd> 
<dt>FTW_D</dt> 
<dd>Directory.</dd> 
<dt>FTW_DNR</dt> 
<dd>Directory without read permission.</dd> 
<dt>FTW_DP</dt> 
<dd>Directory with subdirectories visited.</dd> 
<dt>FTW_NS</dt> 
<dd>Unknown type; <i>stat</i>() failed.</dd> 
<dt>FTW_SL</dt> 
<dd>Symbolic link.</dd> 
<dt>FTW_SLN</dt> 
<dd>Symbolic link that names a nonexistent file.</dd>
</dl>
<p>The <i>&lt;ftw.h&gt;</i> header shall define the following symbolic constants for use as values of the fourth argument to <i>nftw</i>():</p>
<dl> 
<dt>FTW_PHYS</dt> 
<dd>Physical walk, does not follow symbolic links. Otherwise, <i>nftw</i>() follows links but does not walk down any path that crosses itself.</dd> 
<dt>FTW_MOUNT</dt> 
<dd>The walk does not cross a mount point.</dd> 
<dt>FTW_DEPTH</dt> 
<dd>All subdirectories are visited before the directory itself.</dd> 
<dt>FTW_CHDIR</dt> 
<dd>The walk changes to each directory before reading it.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int ftw(const char *, int (*)(const char *, const struct stat *,
    int), int);
int nftw(const char *, int (*)(const char *, const struct stat *,
    int, struct FTW *), int, int);</pre> <p>The <i>&lt;ftw.h&gt;</i> header shall define the <b>stat</b> structure and the symbolic names for <i>st_mode</i> and the file type test macros as described in <i>&lt;sys/stat.h&gt;</i>.</p>
<p>Inclusion of the <i>&lt;ftw.h&gt;</i> header may also make visible all symbols from <i>&lt;sys/stat.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_stat.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>ftw</i>()</i>, <i><i>nftw</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
