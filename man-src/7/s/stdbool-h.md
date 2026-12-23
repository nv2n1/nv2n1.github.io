---
title: "stdbool.h(7)"
name: "stdbool-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-stdbool-h/"
description: "stdbool.h – boolean type and values"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>stdbool.h – boolean type and values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The functionality described on this reference page is aligned with the ISO C standard. Any conflict between the requirements described here and the ISO C standard is unintentional. This volume of POSIX.1‐2017 defers to the ISO C standard.</p>
<p>The <i>&lt;stdbool.h&gt;</i> header shall define the following macros:</p>
<dl> 
<dt>bool</dt> 
<dd>Expands to <b>_Bool</b>.</dd> 
<dt>true</dt> 
<dd>Expands to the integer constant 1.</dd> 
<dt>false</dt> 
<dd>Expands to the integer constant 0.</dd> 
<dt>__bool_true_false_are_defined</dt> 
<dd>Expands to the integer constant 1.</dd>
</dl>
<p>An application may undefine and then possibly redefine the macros bool, true, and false.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The ability to undefine and redefine the macros bool, true, and false is an obsolescent feature and may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p>None.</p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
