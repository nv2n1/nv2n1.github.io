---
title: "dlfcn.h(7)"
name: "dlfcn-h"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dlfcn-h/"
description: "dlfcn.h – dynamic linking"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>dlfcn.h – dynamic linking</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;dlfcn.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;dlfcn.h&gt;</i> header shall define at least the following symbolic constants for use in the construction of a <i>dlopen</i>() <i>mode</i> argument:</p>
<dl> 
<dt>RTLD_LAZY</dt> 
<dd>Relocations are performed at an implementation-defined time.</dd> 
<dt>RTLD_NOW</dt> 
<dd>Relocations are performed when the object is loaded.</dd> 
<dt>RTLD_GLOBAL</dt> 
<dd>All symbols are available for relocation processing of other modules.</dd> 
<dt>RTLD_LOCAL</dt> 
<dd>All symbols are not made available for relocation processing by other modules.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int    dlclose(void *);
char  *dlerror(void);
void  *dlopen(const char *, int);
void  *dlsym(void *restrict, const char *restrict);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>dlclose</i>()</i>, <i><i>dlerror</i>()</i>, <i><i>dlopen</i>()</i>, <i><i>dlsym</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
