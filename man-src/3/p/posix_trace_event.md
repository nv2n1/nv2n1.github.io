---
title: "posix_trace_event(3)"
name: "posix_trace_event"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_event/"
description: "posix_trace_event, posix_trace_eventid_open – trace functions for instrumenting application code (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_event, posix_trace_eventid_open – trace functions for instrumenting application code (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;trace.h&gt;
void posix_trace_event(trace_event_id_t event_id,
    const void *restrict data_ptr, size_t data_len);
int posix_trace_eventid_open(const char *restrict event_name,
    trace_event_id_t *restrict event_id);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_event</i>() function shall record the <i>event_id</i> and the user data pointed to by <i>data_ptr</i> in the trace stream into which the calling process is being traced and in which <i>event_id</i> is not filtered out. If the total size of the user trace event data represented by <i>data_len</i> is not greater than the declared maximum size for user trace event data, then the <i>truncation-status</i> attribute of the trace event recorded is POSIX_TRACE_NOT_TRUNCATED. Otherwise, the user trace event data is truncated to this declared maximum size and the <i>truncation-status</i> attribute of the trace event recorded is POSIX_TRACE_TRUNCATED_RECORD.</p>
<p>If there is no trace stream created for the process or if the created trace stream is not running, or if the trace event specified by <i>event_id</i> is filtered out in the trace stream, the <i>posix_trace_event</i>() function shall have no effect.</p>
<p>The <i>posix_trace_eventid_open</i>() function shall associate a user trace event name with a trace event type identifier for the calling process. The trace event name is the string pointed to by the argument <i>event_name</i>. It shall have a maximum of {TRACE_EVENT_NAME_MAX} characters (which has the minimum value {_POSIX_TRACE_EVENT_NAME_MAX}). The number of user trace event type identifiers that can be defined for any given process is limited by the maximum value {TRACE_USER_EVENT_MAX}, which has the minimum value {POSIX_TRACE_USER_EVENT_MAX}.</p>
<p>If the Trace Inherit option is not supported, the <i>posix_trace_eventid_open</i>() function shall associate the user trace event name pointed to by the <i>event_name</i> argument with a trace event type identifier that is unique for the traced process, and is returned in the variable pointed to by the <i>event_id</i> argument. If the user trace event name has already been mapped for the traced process, then the previously assigned trace event type identifier shall be returned. If the per-process user trace event name limit represented by {TRACE_USER_EVENT_MAX} has been reached, the pre-defined POSIX_TRACE_UNNAMED_USEREVENT (see <i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>) user trace event shall be returned.</p>
<p>If the Trace Inherit option is supported, the <i>posix_trace_eventid_open</i>() function shall associate the user trace event name pointed to by the <i>event_name</i> argument with a trace event type identifier that is unique for all the processes being traced in this same trace stream, and is returned in the variable pointed to by the <i>event_id</i> argument. If the user trace event name has already been mapped for the traced processes, then the previously assigned trace event type identifier shall be returned. If the per-process user trace event name limit represented by {TRACE_USER_EVENT_MAX} has been reached, the pre-defined POSIX_TRACE_UNNAMED_USEREVENT (<i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>) user trace event shall be returned.</p>
<dl> 
<dt><b>Note:</b></dt> 
<dd>The above procedure, together with the fact that multiple processes can only be traced into the same trace stream by inheritance, ensure that all the processes that are traced into a trace stream have the same mapping of trace event names to trace event type identifiers.</dd>
</dl>
<p>If there is no trace stream created, the <i>posix_trace_eventid_open</i>() function shall store this information for future trace streams created for this process.</p> <h2>RETURN VALUE</h2>
<p>No return value is defined for the <i>posix_trace_event</i>() function.</p>
<p>Upon successful completion, the <i>posix_trace_eventid_open</i>() function shall return a value of zero. Otherwise, it shall return the corresponding error number. The <i>posix_trace_eventid_open</i>() function stores the trace event type identifier value in the object pointed to by <i>event_id</i>, if successful.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_eventid_open</i>() function shall fail if:</p>
<dl> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The size of the name pointed to by the <i>event_name</i> argument was longer than the implementation-defined value {TRACE_EVENT_NAME_MAX}.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_event</i>() and <i>posix_trace_eventid_open</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Table 2-7</i>, <i>Trace Option: User Trace Event</i>, <i><i>exec</i></i>, <i><i>posix_trace_eventid_equal</i>()</i>, <i><i>posix_trace_start</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
