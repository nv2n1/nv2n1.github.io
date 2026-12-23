---
title: "posix_trace_start(3)"
name: "posix_trace_start"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_start/"
description: "posix_trace_start, posix_trace_stop – trace start and stop (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_start, posix_trace_stop – trace start and stop (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_start(trace_id_t trid);
int posix_trace_stop (trace_id_t trid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_start</i>() and <i>posix_trace_stop</i>() functions, respectively, shall start and stop the trace stream identified by the argument <i>trid</i>.</p>
<p>The effect of calling the <i>posix_trace_start</i>() function shall be recorded in the trace stream as the POSIX_TRACE_START system trace event and the status of the trace stream shall become POSIX_TRACE_RUNNING. If the trace stream is in progress when this function is called, the POSIX_TRACE_START system trace event shall not be recorded and the trace stream shall continue to run. If the trace stream is full, the POSIX_TRACE_START system trace event shall not be recorded and the status of the trace stream shall not be changed.</p>
<p>The effect of calling the <i>posix_trace_stop</i>() function shall be recorded in the trace stream as the POSIX_TRACE_STOP system trace event and the status of the trace stream shall become POSIX_TRACE_SUSPENDED. If the trace stream is suspended when this function is called, the POSIX_TRACE_STOP system trace event shall not be recorded and the trace stream shall remain suspended. If the trace stream is full, the POSIX_TRACE_STOP system trace event shall not be recorded and the status of the trace stream shall not be changed.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the argument <i>trid</i> does not correspond to an active trace stream and thus no trace stream was started or stopped.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal and thus the trace stream was not necessarily started or stopped.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_start</i>() and <i>posix_trace_stop</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_create</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
