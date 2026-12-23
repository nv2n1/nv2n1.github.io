---
title: "utmpx.h(7)"
name: "utmpx-h"
section: "7"
letter: "u"
url: "/docs/linux/man/7-utmpx-h/"
description: "utmpx.h – user accounting database definitions"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>utmpx.h – user accounting database definitions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utmpx.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;utmpx.h&gt;</i> header shall define the <b>utmpx</b> structure that shall include at least the following members:</p>
 <pre>char            ut_user[]  User login name.
char            ut_id[]    Unspecified initialization process identifier.
char            ut_line[]  Device name.
pid_t           ut_pid     Process ID.
short           ut_type    Type of entry.
struct timeval  ut_tv      Time entry was made.</pre> <p>The <i>&lt;utmpx.h&gt;</i> header shall define the <b>pid_t</b> type through <b>typedef</b>, as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;utmpx.h&gt;</i> header shall define the <b>timeval</b> structure as described in <i>&lt;sys/time.h&gt;</i>.</p>
<p>Inclusion of the <i>&lt;utmpx.h&gt;</i> header may also make visible all symbols from <i>&lt;sys/time.h&gt;</i>.</p>
<p>The <i>&lt;utmpx.h&gt;</i> header shall define the following symbolic constants as possible values for the <i>ut_type</i> member of the <b>utmpx</b> structure:</p>
<dl> 
<dt>EMPTY</dt> 
<dd>No valid user accounting information.</dd> 
<dt>BOOT_TIME</dt> 
<dd>Identifies time of system boot.</dd> 
<dt>OLD_TIME</dt> 
<dd>Identifies time when system clock changed.</dd> 
<dt>NEW_TIME</dt> 
<dd>Identifies time after system clock changed.</dd> 
<dt>USER_PROCESS</dt> 
<dd>Identifies a process.</dd> 
<dt>INIT_PROCESS</dt> 
<dd>Identifies a process spawned by the init process.</dd> 
<dt>LOGIN_PROCESS</dt> 
<dd>Identifies the session leader of a logged-in user.</dd> 
<dt>DEAD_PROCESS</dt> 
<dd>Identifies a session leader who has exited.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>void          endutxent(void);
struct utmpx *getutxent(void);
struct utmpx *getutxid(const struct utmpx *);
struct utmpx *getutxline(const struct utmpx *);
struct utmpx *pututxline(const struct utmpx *);
void          setutxent(void);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_time.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>endutxent</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
