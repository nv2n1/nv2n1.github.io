---
title: "posix_trace_getnext_event(3)"
name: "posix_trace_getnext_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_getnext_event/"
description: "posix_trace_getnext_event, posix_trace_timedgetnext_event, posix_trace_trygetnext_event – retrieve a trace event (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_getnext_event, posix_trace_timedgetnext_event, posix_trace_trygetnext_event – retrieve a trace event (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;trace.h&gt;
int posix_trace_getnext_event(trace_id_t trid,
    struct posix_trace_event_info *restrict event,
    void *restrict data, size_t num_bytes,
    size_t *restrict data_len, int *restrict unavailable);
int posix_trace_timedgetnext_event(trace_id_t trid,
    struct posix_trace_event_info *restrict event,
    void *restrict data, size_t num_bytes,
    size_t *restrict data_len, int *restrict unavailable,
    const struct timespec *restrict abstime);
int posix_trace_trygetnext_event(trace_id_t trid,
    struct posix_trace_event_info *restrict event,
    void *restrict data, size_t num_bytes,
    size_t *restrict data_len, int *restrict unavailable);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_getnext_event</i>() function shall report a recorded trace event either from an active trace stream without log or a pre-recorded trace stream identified by the <i>trid</i> argument. The <i>posix_trace_trygetnext_event</i>() function shall report a recorded trace event from an active trace stream without log identified by the <i>trid</i> argument.</p>
<p>The trace event information associated with the recorded trace event shall be copied by the function into the structure pointed to by the argument <i>event</i> and the data associated with the trace event shall be copied into the buffer pointed to by the <i>data</i> argument.</p>
<p>The <i>posix_trace_getnext_event</i>() function shall block if the <i>trid</i> argument identifies an active trace stream and there is currently no trace event ready to be retrieved. When returning, if a recorded trace event was reported, the variable pointed to by the <i>unavailable</i> argument shall be set to zero. Otherwise, the variable pointed to by the <i>unavailable</i> argument shall be set to a value different from zero.</p>
<p>The <i>posix_trace_timedgetnext_event</i>() function shall attempt to get another trace event from an active trace stream without log, as in the <i>posix_trace_getnext_event</i>() function. However, if no trace event is available from the trace stream, the implied wait shall be terminated when the timeout specified by the argument <i>abstime</i> expires, and the function shall return the error <b>[ETIMEDOUT]</b>.</p>
<p>The timeout shall expire when the absolute time specified by <i>abstime</i> passes, as measured by the clock upon which timeouts are based (that is, when the value of that clock equals or exceeds <i>abstime</i>), or if the absolute time specified by <i>abstime</i> has already passed at the time of the call.</p>
<p>The timeout shall be based on the CLOCK_REALTIME clock. The resolution of the timeout shall be the resolution of the clock on which it is based. The <b>timespec</b> data type is defined in the <i>&lt;time.h&gt;</i> header.</p>
<p>Under no circumstance shall the function fail with a timeout if a trace event is immediately available from the trace stream. The validity of the <i>abstime</i> argument need not be checked if a trace event is immediately available from the trace stream.</p>
<p>The behavior of this function for a pre-recorded trace stream is unspecified.</p>
<p>The <i>posix_trace_trygetnext_event</i>() function shall not block. This function shall return an error if the <i>trid</i> argument identifies a pre-recorded trace stream. If a recorded trace event was reported, the variable pointed to by the <i>unavailable</i> argument shall be set to zero. Otherwise, if no trace event was reported, the variable pointed to by the <i>unavailable</i> argument shall be set to a value different from zero.</p>
<p>The argument <i>num_bytes</i> shall be the size of the buffer pointed to by the <i>data</i> argument. The argument <i>data_len</i> reports to the application the length in bytes of the data record just transferred. If <i>num_bytes</i> is greater than or equal to the size of the data associated with the trace event pointed to by the <i>event</i> argument, all the recorded data shall be transferred. In this case, the <i>truncation-status</i> member of the trace event structure shall be either POSIX_TRACE_NOT_TRUNCATED, if the trace event data was recorded without truncation while tracing, or POSIX_TRACE_TRUNCATED_RECORD, if the trace event data was truncated when it was recorded. If the <i>num_bytes</i> argument is less than the length of recorded trace event data, the data transferred shall be truncated to a length of <i>num_bytes</i>, the value stored in the variable pointed to by <i>data_len</i> shall be equal to <i>num_bytes</i>, and the <i>truncation-status</i> member of the <i>event</i> structure argument shall be set to POSIX_TRACE_TRUNCATED_READ (see the <b>posix_trace_event_info</b> structure defined in <i>&lt;trace.h&gt;</i>).</p>
<p>The report of a trace event shall be sequential starting from the oldest recorded trace event. Trace events shall be reported in the order in which they were generated, up to an implementation-defined time resolution that causes the ordering of trace events occurring very close to each other to be unknown. Once reported, a trace event cannot be reported again from an active trace stream. Once a trace event is reported from an active trace stream without log, the trace stream shall make the resources associated with that trace event available to record future generated trace events.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>If successful, these functions store:</p>
<dl> 
<dt> *</dt> 
<dd>The recorded trace event in the object pointed to by <i>event</i></dd> 
<dt> *</dt> 
<dd>The trace event information associated with the recorded trace event in the object pointed to by <i>data</i></dd> 
<dt> *</dt> 
<dd>The length of this trace event information in the object pointed to by <i>data_len</i></dd> 
<dt> *</dt> 
<dd>The value of zero in the object pointed to by <i>unavailable</i></dd>
</dl> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The trace stream identifier argument <i>trid</i> is invalid.</dd>
</dl>
<p>The <i>posix_trace_getnext_event</i>() and <i>posix_trace_timedgetnext_event</i>() functions shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal, and so the call had no effect.</dd>
</dl>
<p>The <i>posix_trace_trygetnext_event</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The trace stream identifier argument <i>trid</i> does not correspond to an active trace stream.</dd>
</dl>
<p>The <i>posix_trace_timedgetnext_event</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>There is no trace event immediately available from the trace stream, and the <i>timeout</i> argument is invalid.</dd> 
<dt><b>ETIMEDOUT</b></dt> 
<dd>No trace event was available from the trace stream before the specified timeout <i>timeout</i> expired.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>These functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_close</i>()</i>, <i><i>posix_trace_create</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
