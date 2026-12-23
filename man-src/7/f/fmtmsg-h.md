---
title: "fmtmsg.h(7)"
name: "fmtmsg-h"
section: "7"
letter: "f"
url: "/docs/linux/man/7-fmtmsg-h/"
description: "fmtmsg.h – message display structures"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>fmtmsg.h – message display structures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fmtmsg.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;fmtmsg.h&gt;</i> header shall define the following symbolic constants:</p>
<dl> 
<dt>MM_HARD</dt> 
<dd>Source of the condition is hardware.</dd> 
<dt>MM_SOFT</dt> 
<dd>Source of the condition is software.</dd> 
<dt>MM_FIRM</dt> 
<dd>Source of the condition is firmware.</dd> 
<dt>MM_APPL</dt> 
<dd>Condition detected by application.</dd> 
<dt>MM_UTIL</dt> 
<dd>Condition detected by utility.</dd> 
<dt>MM_OPSYS</dt> 
<dd>Condition detected by operating system.</dd> 
<dt>MM_RECOVER</dt> 
<dd>Recoverable error.</dd> 
<dt>MM_NRECOV</dt> 
<dd>Non-recoverable error.</dd> 
<dt>MM_HALT</dt> 
<dd>Error causing application to halt.</dd> 
<dt>MM_ERROR</dt> 
<dd>Application has encountered a non-fatal fault.</dd> 
<dt>MM_WARNING</dt> 
<dd>Application has detected unusual non-error condition.</dd> 
<dt>MM_INFO</dt> 
<dd>Informative message.</dd> 
<dt>MM_NOSEV</dt> 
<dd>No severity level provided for the message.</dd> 
<dt>MM_PRINT</dt> 
<dd>Display message on standard error.</dd> 
<dt>MM_CONSOLE</dt> 
<dd>Display message on system console.</dd>
</dl>
<p>The table below indicates the null values and identifiers for <i>fmtmsg</i>() arguments. The <i>&lt;fmtmsg.h&gt;</i> header shall define the symbolic constants in the <b>Identifier</b> column, which shall have the type indicated in the <b>Type</b> column:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>Argument</b></td> <td style="text-align: center; border-right-style: solid;"><b>Type</b></td> <td style="text-align: center; border-right-style: solid;"><b>Null-Value</b></td> <td style="text-align: center;"><b>Identifier</b></td> </tr> <tr> <td style="border-right-style: solid;"><i>label</i></td> <td style="border-right-style: solid;"><b>char *</b></td> <td style="border-right-style: solid;">(<b>char</b>*)0</td> <td>MM_NULLLBL</td> </tr> <tr> <td style="border-right-style: solid;"><i>severity</i></td> <td style="border-right-style: solid;"><b>int</b></td> <td style="border-right-style: solid;">0</td> <td>MM_NULLSEV</td> </tr> <tr> <td style="border-right-style: solid;"><i>class</i></td> <td style="border-right-style: solid;"><b>long</b></td> <td style="border-right-style: solid;"><b>0L</b></td> <td>MM_NULLMC</td> </tr> <tr> <td style="border-right-style: solid;"><i>text</i></td> <td style="border-right-style: solid;"><b>char *</b></td> <td style="border-right-style: solid;">(<b>char</b>*)0</td> <td>MM_NULLTXT</td> </tr> <tr> <td style="border-right-style: solid;"><i>action</i></td> <td style="border-right-style: solid;"><b>char *</b></td> <td style="border-right-style: solid;">(<b>char</b>*)0</td> <td>MM_NULLACT</td> </tr> <tr> <td style="border-right-style: solid;"><i>tag</i></td> <td style="border-right-style: solid;"><b>char *</b></td> <td style="border-right-style: solid;">(<b>char</b>*)0</td> <td>MM_NULLTAG</td> </tr>
</table>
<p>The <i>&lt;fmtmsg.h&gt;</i> header shall also define the following symbolic constants for use as return values for <i>fmtmsg</i>():</p>
<dl> 
<dt>MM_OK</dt> 
<dd>The function succeeded.</dd> 
<dt>MM_NOTOK</dt> 
<dd>The function failed completely.</dd> 
<dt>MM_NOMSG</dt> 
<dd>The function was unable to generate a message on standard error, but otherwise succeeded.</dd> 
<dt>MM_NOCON</dt> 
<dd>The function was unable to generate a console message, but otherwise succeeded.</dd>
</dl>
<p>The following shall be declared as a function and may also be defined as a macro. A function prototype shall be provided.</p>
 <pre>int fmtmsg(long, const char *, int,
    const char *, const char *, const char *);</pre> <p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>fmtmsg</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
