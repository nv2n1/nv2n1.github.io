---
title: "fnmatch.h(7)"
name: "fnmatch-h"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fnmatch-h/"
description: "fnmatch.h – filename-matching types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fnmatch.h – filename-matching types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fnmatch.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;fnmatch.h&gt;</i> header shall define the following symbolic constants:</p>
<dl> 
<dt>FNM_NOMATCH</dt> 
<dd>The string does not match the specified pattern.</dd> 
<dt>FNM_PATHNAME</dt> 
<dd>&lt;slash&gt; in <i>string</i> only matches &lt;slash&gt; in <i>pattern</i>.</dd> 
<dt>FNM_PERIOD</dt> 
<dd>Leading &lt;period&gt; in <i>string</i> must be exactly matched by &lt;period&gt; in <i>pattern</i>.</dd> 
<dt>FNM_NOESCAPE</dt> 
<dd>Disable backslash escaping.</dd>
</dl>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>int fnmatch(const char *, const char *, int);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>fnmatch</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
