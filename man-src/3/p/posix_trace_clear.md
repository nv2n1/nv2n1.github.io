---
title: "posix_trace_clear(3)"
name: "posix_trace_clear"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_clear/"
description: "posix_trace_clear – clear trace stream and trace log (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_clear – clear trace stream and trace log (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;trace.h&gt;
int posix_trace_clear(trace_id_t trid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_clear</i>() function shall reinitialize the trace stream identified by the argument <i>trid</i> as if it were returning from the <i>posix_trace_create</i>() function, except that the same allocated resources shall be reused, the mapping of trace event type identifiers to trace event names shall be unchanged, and the trace stream status shall remain unchanged (that is, if it was running, it remains running and if it was suspended, it remains suspended).</p>
<p>All trace events in the trace stream recorded before the call to <i>posix_trace_clear</i>() shall be lost. The <i>posix_stream_full_status</i> status shall be set to POSIX_TRACE_NOT_FULL. There is no guarantee that all trace events that occurred during the <i>posix_trace_clear</i>() call are recorded; the behavior with respect to trace points that may occur during this call is unspecified.</p>
<p>If the Trace Log option is supported and the trace stream has been created with a log, the <i>posix_trace_clear</i>() function shall reinitialize the trace stream with the same behavior as if the trace stream was created without the log, plus it shall reinitialize the trace log associated with the trace stream identified by the argument <i>trid</i> as if it were returning from the <i>posix_trace_create_withlog</i>() function, except that the same allocated resources, for the trace log, may be reused and the associated trace stream status remains unchanged. The first trace event recorded in the trace log after the call to <i>posix_trace_clear</i>() shall be the same as the first trace event recorded in the active trace stream after the call to <i>posix_trace_clear</i>(). The <i>posix_log_full_status</i> status shall be set to POSIX_TRACE_NOT_FULL. There is no guarantee that all trace events that occurred during the <i>posix_trace_clear</i>() call are recorded in the trace log; the behavior with respect to trace points that may occur during this call is unspecified. If the log full policy is POSIX_TRACE_APPEND, the effect of a call to this function is unspecified for the trace log associated with the trace stream identified by the <i>trid</i> argument.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>posix_trace_clear</i>() function shall return a value of zero. Otherwise, it shall return the corresponding error number.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_clear</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>trid</i> argument does not correspond to an active trace stream.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_clear</i>() function may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_attr_destroy</i>()</i>, <i><i>posix_trace_create</i>()</i>, <i><i>posix_trace_get_attr</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
