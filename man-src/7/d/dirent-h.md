---
title: "dirent.h(7)"
name: "dirent-h"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dirent-h/"
description: "dirent.h – format of directory entries"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>dirent.h – format of directory entries</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dirent.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The internal format of directories is unspecified.</p>
<p>The <i>&lt;dirent.h&gt;</i> header shall define the following type:</p>
<dl> 
<dt><b>DIR</b></dt> 
<dd>A type representing a directory stream. The <b>DIR</b> type may be an incomplete type.</dd>
</dl>
<p>It shall also define the structure <b>dirent</b> which shall include the following members:</p>
 <pre>ino_t  d_ino       File serial number.
char   d_name[]    Filename string of entry.</pre> <p>The <i>&lt;dirent.h&gt;</i> header shall define the <b>ino_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The array <i>d_name</i> is of unspecified size, but shall contain a filename of at most {NAME_MAX} bytes followed by a terminating null byte.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int            alphasort(const struct dirent **, const struct dirent **);
int            closedir(DIR *);
int            dirfd(DIR *);
DIR           *fdopendir(int);
DIR           *opendir(const char *);
struct dirent *readdir(DIR *);
int            readdir_r(DIR *restrict, struct dirent *restrict,
                   struct dirent **restrict);
void           rewinddir(DIR *);
int            scandir(const char *, struct dirent ***,
                   int (*)(const struct dirent *),
                   int (*)(const struct dirent **,
                   const struct dirent **));
void           seekdir(DIR *, long);
long           telldir(DIR *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>Information similar to that in the <i>&lt;dirent.h&gt;</i> header is contained in a file <i>&lt;sys/dir.h&gt;</i> in 4.2 BSD and 4.3 BSD. The equivalent in these implementations of <b>struct dirent</b> from this volume of POSIX.1‐2017 is <b>struct direct</b>. The filename was changed because the name <i>&lt;sys/dir.h&gt;</i> was also used in earlier implementations to refer to definitions related to the older access method; this produced name conflicts. The name of the structure was changed because this volume of POSIX.1‐2017 does not completely define what is in the structure, so it could be different on some implementations from <b>struct direct</b>.</p>
<p>The name of an array of <b>char</b> of an unspecified size should not be used as an lvalue. Use of:</p>
 <pre>sizeof(d_name)</pre> <p>is incorrect; use:</p>
 <pre>strlen(d_name)</pre> <p>instead.</p>
<p>The array of <b>char</b> <i>d_name</i> is not a fixed size. Implementations may need to declare <b>struct dirent</b> with an array size for <i>d_name</i> of 1, but the actual number of bytes provided matches (or only slightly exceeds) the length of the filename string.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>alphasort</i>()</i>, <i><i>closedir</i>()</i>, <i><i>dirfd</i>()</i>, <i><i>fdopendir</i>()</i>, <i><i>readdir</i>()</i>, <i><i>rewinddir</i>()</i>, <i><i>seekdir</i>()</i>, <i><i>telldir</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
