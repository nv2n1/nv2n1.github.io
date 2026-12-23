---
title: "nl_types.h(7)"
name: "nl_types-h"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nl_types-h/"
description: "nl_types.h – data types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>nl_types.h – data types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nl_types.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;nl_types.h&gt;</i> header shall define at least the following types:</p>
<dl> 
<dt><b>nl_catd</b></dt> 
<dd>Used by the message catalog functions <i>catopen</i>(), <i>catgets</i>(), and <i>catclose</i>() to identify a catalog descriptor.</dd> 
<dt><b>nl_item</b></dt> 
<dd>Used by <i>nl_langinfo</i>() to identify items of <i>langinfo</i> data. Values of objects of type <b>nl_item</b> are defined in <i>&lt;langinfo.h&gt;</i>.</dd>
</dl>
<p>The <i>&lt;nl_types.h&gt;</i> header shall define at least the following symbolic constants:</p>
<dl> 
<dt>NL_SETD</dt> 
<dd>Used by <i>gencat</i> when no $<i>set</i> directive is specified in a message text source file. This constant can be passed as the value of <i>set_id</i> on subsequent calls to <i>catgets</i>() (that is, to retrieve messages from the default message set). The value of NL_SETD is implementation-defined.</dd> 
<dt>NL_CAT_LOCALE</dt> 
<dd>Value that must be passed as the <i>oflag</i> argument to <i>catopen</i>() to ensure that message catalog selection depends on the <i>LC_MESSAGES</i> locale category, rather than directly on the <i>LANG</i> environment variable.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int       catclose(nl_catd);
char     *catgets(nl_catd, int, int, const char *);
nl_catd   catopen(const char *, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;langinfo.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>catclose</i>()</i>, <i><i>catgets</i>()</i>, <i><i>catopen</i>()</i>, <i><i>nl_langinfo</i>()</i></p>
<p>The Shell and Utilities volume of POSIX.1‐2017, <i><i>gencat</i></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
