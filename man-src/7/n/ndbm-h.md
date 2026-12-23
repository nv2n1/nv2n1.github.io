---
title: "ndbm.h(7)"
name: "ndbm-h"
section: "7"
letter: "n"
url: "/docs/linux/man/7-ndbm-h/"
description: "ndbm.h – definitions for ndbm database operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ndbm.h – definitions for ndbm database operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ndbm.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;ndbm.h&gt;</i> header shall define the <b>datum</b> type as a structure, which shall include at least the following members:</p>
 <pre>void   *dptr  A pointer to the application's data.
size_t  dsize The size of the object pointed to by <i>dptr.</i></pre> <p>The <i>&lt;ndbm.h&gt;</i> header shall define the <b>size_t</b> type as described in <i>&lt;stddef.h&gt;</i>.</p>
<p>The <i>&lt;ndbm.h&gt;</i> header shall define the <b>DBM</b> type.</p>
<p>The <i>&lt;ndbm.h&gt;</i> header shall define the following symbolic constants as possible values for the <i>store_mode</i> argument to <i>dbm_store</i>():</p>
<dl> 
<dt>DBM_INSERT</dt> 
<dd>Insertion of new entries only.</dd> 
<dt>DBM_REPLACE</dt> 
<dd>Allow replacing existing entries.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int     dbm_clearerr(DBM *);
void    dbm_close(DBM *);
int     dbm_delete(DBM *, datum);
int     dbm_error(DBM *);
datum   dbm_fetch(DBM *, datum);
datum   dbm_firstkey(DBM *);
datum   dbm_nextkey(DBM *);
DBM    *dbm_open(const char *, int, mode_t);
int     dbm_store(DBM *, datum, datum, int);</pre> <p>The <i>&lt;ndbm.h&gt;</i> header shall define the <b>mode_t</b> type through <b>typedef</b>, as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;stddef.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>dbm_clearerr</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
