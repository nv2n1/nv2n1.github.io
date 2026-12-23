---
title: "iconv.h(7)"
name: "iconv-h"
section: "7"
letter: "i"
url: "/docs/linux/man/7-iconv-h/"
description: "iconv.h – codeset conversion facility"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>iconv.h – codeset conversion facility</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iconv.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;iconv.h&gt;</i> header shall define the following types:</p>
<dl> 
<dt><b>iconv_t</b></dt> 
<dd>Identifies the conversion from one codeset to another.</dd> 
<dt><b>size_t</b></dt> 
<dd>As described in <i>&lt;sys/types.h&gt;</i>.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>size_t  iconv(iconv_t, char **restrict, size_t *restrict,
            char **restrict, size_t *restrict);
int     iconv_close(iconv_t);
iconv_t iconv_open(const char *, const char *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>iconv</i>()</i>, <i><i>iconv_close</i>()</i>, <i><i>iconv_open</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
