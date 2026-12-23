---
title: "posix_trace_eventtypelist_getnext_id(3)"
name: "posix_trace_eventtypelist_getnext_id"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_eventtypelist_getnext_id/"
description: "posix_trace_eventtypelist_getnext_id, posix_trace_eventtypelist_rewind – iterate over a mapping of trace event types (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_eventtypelist_getnext_id, posix_trace_eventtypelist_rewind – iterate over a mapping of trace event types (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_eventtypelist_getnext_id(trace_id_t trid,
    trace_event_id_t *restrict event, int *restrict unavailable);
int posix_trace_eventtypelist_rewind(trace_id_t trid);</code></pre><h2>DESCRIPTION</h2>
<p>The first time <i>posix_trace_eventtypelist_getnext_id</i>() is called, the function shall return in the variable pointed to by <i>event</i> the first trace event type identifier of the list of trace events of the trace stream identified by the <i>trid</i> argument. Successive calls to <i>posix_trace_eventtypelist_getnext_id</i>() return in the variable pointed to by <i>event</i> the next trace event type identifier in that same list. Each time a trace event type identifier is successfully written into the variable pointed to by the <i>event</i> argument, the variable pointed to by the <i>unavailable</i> argument shall be set to zero. When no more trace event type identifiers are available, and so none is returned, the variable pointed to by the <i>unavailable</i> argument shall be set to a value different from zero.</p>
<p>The <i>posix_trace_eventtypelist_rewind</i>() function shall reset the next trace event type identifier to be read to the first trace event type identifier from the list of trace events used in the trace stream identified by <i>trid</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>The <i>posix_trace_eventtypelist_getnext_id</i>() function stores the trace event type identifier value in the object pointed to by <i>event</i>, if successful.</p> <h2>ERRORS</h2>
<p>These functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>trid</i> argument was not a valid trace stream identifier.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_eventtypelist_getnext_id</i>() and <i>posix_trace_eventtypelist_rewind</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_event</i>()</i>, <i><i>posix_trace_eventid_equal</i>()</i>, <i><i>posix_trace_getnext_event</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
