---
title: "ulimit.h(7)"
name: "ulimit-h"
section: "7"
letter: "u"
url: "/docs/linux/man/7-ulimit-h/"
description: "ulimit.h – ulimit commands"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>ulimit.h – ulimit commands</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ulimit.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;ulimit.h&gt;</i> header shall define the symbolic constants used by the <i>ulimit</i>() function.</p>
<p>Symbolic constants:</p>
<dl> 
<dt>UL_GETFSIZE</dt> 
<dd>Get maximum file size.</dd> 
<dt>UL_SETFSIZE</dt> 
<dd>Set maximum file size.</dd>
</dl>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>long ulimit(int, ...);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>See <i>ulimit</i>().</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>ulimit</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
