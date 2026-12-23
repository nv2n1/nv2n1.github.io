---
title: "posix_trace_eventid_equal(3)"
name: "posix_trace_eventid_equal"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_eventid_equal/"
description: "posix_trace_eventid_equal, posix_trace_eventid_get_name, posix_trace_trid_eventid_open – manipulate the trace event type identifier (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_eventid_equal, posix_trace_eventid_get_name, posix_trace_trid_eventid_open – manipulate the trace event type identifier (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_eventid_equal(trace_id_t trid, trace_event_id_t event1,
    trace_event_id_t event2);
int posix_trace_eventid_get_name(trace_id_t trid,
    trace_event_id_t event, char *event_name);
int posix_trace_trid_eventid_open(trace_id_t trid,
    const char *restrict event_name,
    trace_event_id_t *restrict event);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_eventid_equal</i>() function shall compare the trace event type identifiers <i>event1</i> and <i>event2</i> from the same trace stream or the same trace log identified by the <i>trid</i> argument. If the trace event type identifiers <i>event1</i> and <i>event2</i> are from different trace streams, the return value shall be unspecified.</p>
<p>The <i>posix_trace_eventid_get_name</i>() function shall return, in the argument pointed to by <i>event_name</i>, the trace event name associated with the trace event type identifier identified by the argument <i>event</i>, for the trace stream or for the trace log identified by the <i>trid</i> argument. The name of the trace event shall have a maximum of {TRACE_EVENT_NAME_MAX} characters (which has the minimum value {_POSIX_TRACE_EVENT_NAME_MAX}). Successive calls to this function with the same trace event type identifier and the same trace stream identifier shall return the same event name.</p>
<p>The <i>posix_trace_trid_eventid_open</i>() function shall associate a user trace event name with a trace event type identifier for a given trace stream. The trace stream is identified by the <i>trid</i> argument, and it shall be an active trace stream. The trace event name is the string pointed to by the argument <i>event_name</i>. It shall have a maximum of {TRACE_EVENT_NAME_MAX} characters (which has the minimum value {_POSIX_TRACE_EVENT_NAME_MAX}). The number of user trace event type identifiers that can be defined for any given process is limited by the maximum value {TRACE_USER_EVENT_MAX}, which has the minimum value {_POSIX_TRACE_USER_EVENT_MAX}.</p>
<p>If the Trace Inherit option is not supported, the <i>posix_trace_trid_eventid_open</i>() function shall associate the user trace event name pointed to by the <i>event_name</i> argument with a trace event type identifier that is unique for the process being traced in the trace stream identified by the <i>trid</i> argument, and is returned in the variable pointed to by the <i>event</i> argument. If the user trace event name has already been mapped for the traced process, then the previously assigned trace event type identifier shall be returned. If the per-process user trace event name limit represented by {TRACE_USER_EVENT_MAX} has been reached, the pre-defined POSIX_TRACE_UNNAMED_USEREVENT (see <i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>) user trace event shall be returned.</p>
<p>If the Trace Inherit option is supported, the <i>posix_trace_trid_eventid_open</i>() function shall associate the user trace event name pointed to by the <i>event_name</i> argument with a trace event type identifier that is unique for all the processes being traced in the trace stream identified by the <i>trid</i> argument, and is returned in the variable pointed to by the <i>event</i> argument. If the user trace event name has already been mapped for the traced processes, then the previously assigned trace event type identifier shall be returned. If the per-process user trace event name limit represented by {TRACE_USER_EVENT_MAX} has been reached, the pre-defined POSIX_TRACE_UNNAMED_USEREVENT (see <i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>) user trace event shall be returned.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, the <i>posix_trace_eventid_get_name</i>() and <i>posix_trace_trid_eventid_open</i>() functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>The <i>posix_trace_eventid_equal</i>() function shall return a non-zero value if <i>event1</i> and <i>event2</i> are equal; otherwise, a value of zero shall be returned. No errors are defined. If either <i>event1</i> or <i>event2</i> are not valid trace event type identifiers for the trace stream specified by <i>trid</i> or if the <i>trid</i> is invalid, the behavior shall be unspecified.</p>
<p>The <i>posix_trace_eventid_get_name</i>() function stores the trace event name value in the object pointed to by <i>event_name</i>, if successful.</p>
<p>The <i>posix_trace_trid_eventid_open</i>() function stores the trace event type identifier value in the object pointed to by <i>event</i>, if successful.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_eventid_get_name</i>() and <i>posix_trace_trid_eventid_open</i>() functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>trid</i> argument was not a valid trace stream identifier.</dd>
</dl>
<p>The <i>posix_trace_trid_eventid_open</i>() function shall fail if:</p>
<dl> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The size of the name pointed to by the <i>event_name</i> argument was longer than the implementation-defined value {TRACE_EVENT_NAME_MAX}.</dd>
</dl>
<p>The <i>posix_trace_eventid_get_name</i>() function shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The trace event type identifier <i>event</i> was not associated with any name.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_eventid_equal</i>(), <i>posix_trace_eventid_get_name</i>(), and <i>posix_trace_trid_eventid_open</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>, <i><i>exec</i></i>, <i><i>posix_trace_event</i>()</i>, <i><i>posix_trace_getnext_event</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
