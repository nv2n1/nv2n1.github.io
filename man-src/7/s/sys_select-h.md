---
title: "sys_select.h(7)"
name: "sys_select-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_select-h/"
description: "sys/select.h – select types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/select.h – select types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/select.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/select.h&gt;</i> header shall define the <b>timeval</b> structure, which shall include at least the following members:</p>
 <pre>time_t         tv_sec      Seconds.
suseconds_t    tv_usec     Microseconds.</pre> <p>The <i>&lt;sys/select.h&gt;</i> header shall define the <b>time_t</b> and <b>suseconds_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;sys/select.h&gt;</i> header shall define the <b>sigset_t</b> type as described in <i>&lt;signal.h&gt;</i>.</p>
<p>The <i>&lt;sys/select.h&gt;</i> header shall define the <b>timespec</b> structure as described in <i>&lt;time.h&gt;</i>.</p>
<p>The <i>&lt;sys/select.h&gt;</i> header shall define the <b>fd_set</b> type as a structure.</p>
<p>The <i>&lt;sys/select.h&gt;</i> header shall define the following symbolic constant, which shall have a value suitable for use in <b>#if</b> preprocessing directives:</p>
<dl> 
<dt>FD_SETSIZE</dt> 
<dd>Maximum number of file descriptors in an <b>fd_set</b> structure.</dd>
</dl>
<p>The following shall be declared as functions, defined as macros, or both. If functions are declared, function prototypes shall be provided.</p>
 <pre>void FD_CLR(int, fd_set *);
int  FD_ISSET(int, fd_set *);
void FD_SET(int, fd_set *);
void FD_ZERO(fd_set *);</pre> <p>If implemented as macros, these may evaluate their arguments more than once, so applications should ensure that the arguments they supply are never expressions with side-effects.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int  pselect(int, fd_set *restrict, fd_set *restrict, fd_set *restrict,
         const struct timespec *restrict, const sigset_t *restrict);
int  select(int, fd_set *restrict, fd_set *restrict, fd_set *restrict,
         struct timeval *restrict);</pre> <p>Inclusion of the <i>&lt;sys/select.h&gt;</i> header may make visible all symbols from the headers <i>&lt;signal.h&gt;</i> and <i>&lt;time.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;signal.h&gt;</b></i>, <i><b>&lt;sys_time.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;time.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>pselect</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
