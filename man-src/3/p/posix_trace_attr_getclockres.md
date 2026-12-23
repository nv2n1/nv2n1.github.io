---
title: "posix_trace_attr_getclockres(3)"
name: "posix_trace_attr_getclockres"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_attr_getclockres/"
description: "posix_trace_attr_getclockres, posix_trace_attr_getcreatetime, posix_trace_attr_getgenversion, posix_trace_attr_getname, posix_trace_attr_setname – retrieve and set information about a trace stream (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_attr_getclockres, posix_trace_attr_getcreatetime, posix_trace_attr_getgenversion, posix_trace_attr_getname, posix_trace_attr_setname – retrieve and set information about a trace stream (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
#include &lt;trace.h&gt;
int posix_trace_attr_getclockres(const trace_attr_t *attr,
    struct timespec *resolution);
int posix_trace_attr_getcreatetime(const trace_attr_t *attr,
    struct timespec *createtime);
#include &lt;trace.h&gt;
int posix_trace_attr_getgenversion(const trace_attr_t *attr,
    char *genversion);
int posix_trace_attr_getname(const trace_attr_t *attr,
    char *tracename);
int posix_trace_attr_setname(trace_attr_t *attr,
    const char *tracename);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_attr_getclockres</i>() function shall copy the clock resolution of the clock used to generate timestamps from the <i>clock-resolution</i> attribute of the attributes object pointed to by the <i>attr</i> argument into the structure pointed to by the <i>resolution</i> argument.</p>
<p>The <i>posix_trace_attr_getcreatetime</i>() function shall copy the trace stream creation time from the <i>creation-time</i> attribute of the attributes object pointed to by the <i>attr</i> argument into the structure pointed to by the <i>createtime</i> argument. The <i>creation-time</i> attribute shall represent the time of creation of the trace stream.</p>
<p>The <i>posix_trace_attr_getgenversion</i>() function shall copy the string containing version information from the <i>generation-version</i> attribute of the attributes object pointed to by the <i>attr</i> argument into the string pointed to by the <i>genversion</i> argument. The <i>genversion</i> argument shall be the address of a character array which can store at least {TRACE_NAME_MAX} characters.</p>
<p>The <i>posix_trace_attr_getname</i>() function shall copy the string containing the trace name from the <i>trace-name</i> attribute of the attributes object pointed to by the <i>attr</i> argument into the string pointed to by the <i>tracename</i> argument. The <i>tracename</i> argument shall be the address of a character array which can store at least {TRACE_NAME_MAX} characters.</p>
<p>The <i>posix_trace_attr_setname</i>() function shall set the name in the <i>trace-name</i> attribute of the attributes object pointed to by the <i>attr</i> argument, using the trace name string supplied by the <i>tracename</i> argument. If the supplied string contains more than {TRACE_NAME_MAX} characters, the name copied into the <i>trace-name</i> attribute may be truncated to one less than the length of {TRACE_NAME_MAX} characters. The default value is a null string.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>If successful, the <i>posix_trace_attr_getclockres</i>() function stores the <i>clock-resolution</i> attribute value in the object pointed to by <i>resolution</i>. Otherwise, the content of this object is unspecified.</p>
<p>If successful, the <i>posix_trace_attr_getcreatetime</i>() function stores the trace stream creation time in the object pointed to by <i>createtime</i>. Otherwise, the content of this object is unspecified.</p>
<p>If successful, the <i>posix_trace_attr_getgenversion</i>() function stores the trace version information in the string pointed to by <i>genversion</i>. Otherwise, the content of this string is unspecified.</p>
<p>If successful, the <i>posix_trace_attr_getname</i>() function stores the trace name in the string pointed to by <i>tracename</i>. Otherwise, the content of this string is unspecified.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_attr_getclockres</i>(), <i>posix_trace_attr_getcreatetime</i>(), <i>posix_trace_attr_getgenversion</i>(), and <i>posix_trace_attr_getname</i>() functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by one of the arguments is invalid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_attr_getclockres</i>(), <i>posix_trace_attr_getcreatetime</i>(), <i>posix_trace_attr_getgenversion</i>(), <i>posix_trace_attr_getname</i>(), and <i>posix_trace_attr_setname</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_attr_destroy</i>()</i>, <i><i>posix_trace_create</i>()</i>, <i><i>posix_trace_get_attr</i>()</i>, <i><i>uname</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;time.h&gt;</b></i>, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
