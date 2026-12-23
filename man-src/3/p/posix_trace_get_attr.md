---
title: "posix_trace_get_attr(3)"
name: "posix_trace_get_attr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_get_attr/"
description: "posix_trace_get_attr, posix_trace_get_status – retrieve the trace attributes or trace status (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_get_attr, posix_trace_get_status – retrieve the trace attributes or trace status (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_get_attr(trace_id_t trid, trace_attr_t *attr);
int posix_trace_get_status(trace_id_t trid,
    struct posix_trace_status_info *statusinfo);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_get_attr</i>() function shall copy the attributes of the active trace stream identified by <i>trid</i> into the object pointed to by the <i>attr</i> argument. If the Trace Log option is supported, <i>trid</i> may represent a pre-recorded trace log.</p>
<p>The <i>posix_trace_get_status</i>() function shall return, in the structure pointed to by the <i>statusinfo</i> argument, the current trace status for the trace stream identified by the <i>trid</i> argument. These status values returned in the structure pointed to by <i>statusinfo</i> shall have been appropriately read to ensure that the returned values are consistent. If the Trace Log option is supported and the <i>trid</i> argument refers to a pre-recorded trace stream, the status shall be the status of the completed trace stream.</p>
<p>Each time the <i>posix_trace_get_status</i>() function is used, the overrun status of the trace stream shall be reset to POSIX_TRACE_NO_OVERRUN immediately after the call completes. If the Trace Log option is supported, the <i>posix_trace_get_status</i>() function shall behave the same as when the option is not supported except for the following differences:</p>
<dl> 
<dt> *</dt> 
<dd>If the <i>trid</i> argument refers to a trace stream with log, each time the <i>posix_trace_get_status</i>() function is used, the log overrun status of the trace stream shall be reset to POSIX_TRACE_NO_OVERRUN and the <i>flush_error</i> status shall be reset to zero immediately after the call completes.</dd> 
<dt> *</dt> 
<dd>If the <i>trid</i> argument refers to a pre-recorded trace stream, the status returned shall be the status of the completed trace stream and the status values of the trace stream shall not be reset.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>The <i>posix_trace_get_attr</i>() function stores the trace attributes in the object pointed to by <i>attr</i>, if successful.</p>
<p>The <i>posix_trace_get_status</i>() function stores the trace status in the object pointed to by <i>statusinfo</i>, if successful.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The trace stream argument <i>trid</i> does not correspond to a valid active trace stream or a valid trace log.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_get_attr</i>() and <i>posix_trace_get_status</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_attr_destroy</i>()</i>, <i><i>posix_trace_close</i>()</i>, <i><i>posix_trace_create</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
