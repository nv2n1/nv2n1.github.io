---
title: "posix_trace_eventset_add(3)"
name: "posix_trace_eventset_add"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_eventset_add/"
description: "posix_trace_eventset_add, posix_trace_eventset_del, posix_trace_eventset_empty, posix_trace_eventset_fill, posix_trace_eventset_ismember – manipulate trace event type sets (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_eventset_add, posix_trace_eventset_del, posix_trace_eventset_empty, posix_trace_eventset_fill, posix_trace_eventset_ismember – manipulate trace event type sets (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_eventset_add(trace_event_id_t event_id,
    trace_event_set_t *set);
int posix_trace_eventset_del(trace_event_id_t event_id,
    trace_event_set_t *set);
int posix_trace_eventset_empty(trace_event_set_t *set);
int posix_trace_eventset_fill(trace_event_set_t *set, int what);
int posix_trace_eventset_ismember(trace_event_id_t event_id,
    const trace_event_set_t *restrict set, int *restrict ismember);</code></pre><h2>DESCRIPTION</h2>
<p>These primitives manipulate sets of trace event types. They operate on data objects addressable by the application, not on the current trace event filter of any trace stream.</p>
<p>The <i>posix_trace_eventset_add</i>() and <i>posix_trace_eventset_del</i>() functions, respectively, shall add or delete the individual trace event type specified by the value of the argument <i>event_id</i> to or from the trace event type set pointed to by the argument <i>set</i>. Adding a trace event type already in the set or deleting a trace event type not in the set shall not be considered an error.</p>
<p>The <i>posix_trace_eventset_empty</i>() function shall initialize the trace event type set pointed to by the <i>set</i> argument such that all trace event types defined, both system and user, shall be excluded from the set.</p>
<p>The <i>posix_trace_eventset_fill</i>() function shall initialize the trace event type set pointed to by the argument <i>set</i>, such that the set of trace event types defined by the argument <i>what</i> shall be included in the set. The value of the argument <i>what</i> shall consist of one of the following values, as defined in the <i>&lt;trace.h&gt;</i> header:</p>
<dl> 
<dt>POSIX_TRACE_WOPID_EVENTS</dt> 
<dd>All the process-independent implementation-defined system trace event types are included in the set.</dd> 
<dt>POSIX_TRACE_SYSTEM_EVENTS</dt> 
<dd>All the implementation-defined system trace event types are included in the set, as are those defined in POSIX.1‐2008.</dd> 
<dt>POSIX_TRACE_ALL_EVENTS</dt> 
<dd>All trace event types defined, both system and user, are included in the set.</dd>
</dl>
<p>Applications shall call either <i>posix_trace_eventset_empty</i>() or <i>posix_trace_eventset_fill</i>() at least once for each object of type <b>trace_event_set_t</b> prior to any other use of that object. If such an object is not initialized in this way, but is nonetheless supplied as an argument to any of the <i>posix_trace_eventset_add</i>(), <i>posix_trace_eventset_del</i>(), or <i>posix_trace_eventset_ismember</i>() functions, the results are undefined.</p>
<p>The <i>posix_trace_eventset_ismember</i>() function shall test whether the trace event type specified by the value of the argument <i>event_id</i> is a member of the set pointed to by the argument <i>set</i>. The value returned in the object pointed to by <i>ismember</i> argument is zero if the trace event type identifier is not a member of the set and a value different from zero if it is a member of the set.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p> <h2>ERRORS</h2>
<p>These functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of one of the arguments is invalid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_eventset_add</i>(), <i>posix_trace_eventset_del</i>(), <i>posix_trace_eventset_empty</i>(), <i>posix_trace_eventset_fill</i>(), and <i>posix_trace_eventset_ismember</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_eventid_equal</i>()</i>, <i><i>posix_trace_get_filter</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
