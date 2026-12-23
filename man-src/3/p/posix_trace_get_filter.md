---
title: "posix_trace_get_filter(3)"
name: "posix_trace_get_filter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_get_filter/"
description: "posix_trace_get_filter, posix_trace_set_filter – retrieve and set the filter of an initialized trace stream (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_get_filter, posix_trace_set_filter – retrieve and set the filter of an initialized trace stream (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_get_filter(trace_id_t trid, trace_event_set_t *set);
int posix_trace_set_filter(trace_id_t trid,
    const trace_event_set_t *set, int how);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_get_filter</i>() function shall retrieve, into the argument pointed to by <i>set</i>, the actual trace event filter from the trace stream specified by <i>trid</i>.</p>
<p>The <i>posix_trace_set_filter</i>() function shall change the set of filtered trace event types after a trace stream identified by the <i>trid</i> argument is created. This function may be called prior to starting the trace stream, or while the trace stream is active. By default, if no call is made to <i>posix_trace_set_filter</i>(), all trace events shall be recorded (that is, none of the trace event types are filtered out).</p>
<p>If this function is called while the trace is in progress, a special system trace event, POSIX_TRACE_FILTER, shall be recorded in the trace indicating both the old and the new sets of filtered trace event types (see <i>Table 2-4</i>, <i>Trace and Trace Event Filter Options: System Trace Events</i> and <i>Table 2-6</i>, <i>Trace</i>, <i>Trace Log</i>, <i>and Trace Event Filter Options: System Trace Events</i>).</p>
<p>If the <i>posix_trace_set_filter</i>() function is interrupted by a signal, an error shall be returned and the filter shall not be changed. In this case, the state of the trace stream shall not be changed.</p>
<p>The value of the argument <i>how</i> indicates the manner in which the set is to be changed and shall have one of the following values, as defined in the <i>&lt;trace.h&gt;</i> header:</p>
<dl> 
<dt>POSIX_TRACE_SET_EVENTSET</dt> 
<dd>The resulting set of trace event types to be filtered shall be the trace event type set pointed to by the argument <i>set</i>.</dd> 
<dt>POSIX_TRACE_ADD_EVENTSET</dt> 
<dd>The resulting set of trace event types to be filtered shall be the union of the current set and the trace event type set pointed to by the argument <i>set</i>.</dd> 
<dt>POSIX_TRACE_SUB_EVENTSET</dt> 
<dd>The resulting set of trace event types to be filtered shall be all trace event types in the current set that are not in the set pointed to by the argument <i>set</i>; that is, remove each element of the specified set from the current filter.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>The <i>posix_trace_get_filter</i>() function stores the set of filtered trace event types in <i>set</i>, if successful.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>trid</i> argument does not correspond to an active trace stream or the value of the argument pointed to by <i>set</i> is invalid.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_get_filter</i>() and <i>posix_trace_set_filter</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Table 2-4</i>, <i>Trace and Trace Event Filter Options: System Trace Events</i>, <i>Table 2-6</i>, <i>Trace</i>, <i>Trace Log</i>, <i>and Trace Event Filter Options: System Trace Events</i>, <i><i>posix_trace_eventset_add</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
