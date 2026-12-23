---
title: "glob.h(7)"
name: "glob-h"
section: "7"
letter: "g"
url: "/docs/linux/man/7-glob-h/"
description: "glob.h – pathname pattern-matching types"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>glob.h – pathname pattern-matching types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;glob.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;glob.h&gt;</i> header shall define the structures and symbolic constants used by the <i>glob</i>() function.</p>
<p>The <i>&lt;glob.h&gt;</i> header shall define the <b>glob_t</b> structure type, which shall include at least the following members:</p>
 <pre>size_t   gl_pathc Count of paths matched by <i>pattern.</i>
char   **gl_pathv Pointer to a list of matched pathnames.
size_t   gl_offs  Slots to reserve at the beginning of <i>gl_pathv.</i></pre> <p>The <i>&lt;glob.h&gt;</i> header shall define the <b>size_t</b> type as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The <i>&lt;glob.h&gt;</i> header shall define the following symbolic constants as values for the <i>flags</i> argument:</p>
<dl> 
<dt>GLOB_APPEND</dt> 
<dd>Append generated pathnames to those previously obtained.</dd> 
<dt>GLOB_DOOFFS</dt> 
<dd>Specify how many null pointers to add to the beginning of <i>gl_pathv</i>.</dd> 
<dt>GLOB_ERR</dt> 
<dd>Cause <i>glob</i>() to return on error.</dd> 
<dt>GLOB_MARK</dt> 
<dd>Each pathname that is a directory that matches <i>pattern</i> has a &lt;slash&gt; appended.</dd> 
<dt>GLOB_NOCHECK</dt> 
<dd>If <i>pattern</i> does not match any pathname, then return a list consisting of only <i>pattern</i>.</dd> 
<dt>GLOB_NOESCAPE</dt> 
<dd>Disable backslash escaping.</dd> 
<dt>GLOB_NOSORT</dt> 
<dd>Do not sort the pathnames returned.</dd>
</dl>
<p>The <i>&lt;glob.h&gt;</i> header shall define the following symbolic constants as error return values:</p>
<dl> 
<dt>GLOB_ABORTED</dt> 
<dd>The scan was stopped because GLOB_ERR was set or (*<i>errfunc</i>)() returned non-zero.</dd> 
<dt>GLOB_NOMATCH</dt> 
<dd>The pattern does not match any existing pathname, and GLOB_NOCHECK was not set in <i>flags</i>.</dd> 
<dt>GLOB_NOSPACE</dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int  glob(const char *restrict, int, int(*)(const char *, int),
         glob_t *restrict);
void globfree(glob_t *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>glob</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
