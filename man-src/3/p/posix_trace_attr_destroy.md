---
title: "posix_trace_attr_destroy(3)"
name: "posix_trace_attr_destroy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_attr_destroy/"
description: "posix_trace_attr_destroy, posix_trace_attr_init – destroy and initialize the trace stream attributes object (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_attr_destroy, posix_trace_attr_init – destroy and initialize the trace stream attributes object (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_attr_destroy(trace_attr_t *attr);
int posix_trace_attr_init(trace_attr_t *attr);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_attr_destroy</i>() function shall destroy an initialized trace attributes object. A destroyed <i>attr</i> attributes object can be reinitialized using <i>posix_trace_attr_init</i>(); the results of otherwise referencing the object after it has been destroyed are undefined.</p>
<p>The <i>posix_trace_attr_init</i>() function shall initialize a trace attributes object <i>attr</i> with the default value for all of the individual attributes used by a given implementation. The read-only <i>generation-version</i> and <i>clock-resolution</i> attributes of the newly initialized trace attributes object shall be set to their appropriate values (see <i>Section 2.11.1.2</i>, <i>posix_trace_status_info Structure</i>).</p>
<p>Results are undefined if <i>posix_trace_attr_init</i>() is called specifying an already initialized <i>attr</i> attributes object.</p>
<p>Implementations may add extensions to the trace attributes object structure as permitted in the Base Definitions volume of POSIX.1‐2017, <i>Chapter 2</i>, <i>Conformance</i>.</p>
<p>The resulting attributes object (possibly modified by setting individual attributes values), when used by <i>posix_trace_create</i>(), defines the attributes of the trace stream created. A single attributes object can be used in multiple calls to <i>posix_trace_create</i>(). After one or more trace streams have been created using an attributes object, any function affecting that attributes object, including destruction, shall not affect any trace stream previously created. An initialized attributes object also serves to receive the attributes of an existing trace stream or trace log when calling the <i>posix_trace_get_attr</i>() function.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_attr_destroy</i>() function may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>attr</i> is invalid.</dd>
</dl>
<p>The <i>posix_trace_attr_init</i>() function shall fail if:</p>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory exists to initialize the trace attributes object.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_attr_destroy</i>() and <i>posix_trace_attr_init</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_create</i>()</i>, <i><i>posix_trace_get_attr</i>()</i>, <i><i>uname</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
