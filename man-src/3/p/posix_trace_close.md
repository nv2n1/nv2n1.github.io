---
title: "posix_trace_close(3)"
name: "posix_trace_close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_close/"
description: "posix_trace_close, posix_trace_open, posix_trace_rewind – trace log management (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_close, posix_trace_open, posix_trace_rewind – trace log management (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_close(trace_id_t trid);
int posix_trace_open(int file_desc, trace_id_t *trid);
int posix_trace_rewind(trace_id_t trid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_close</i>() function shall deallocate the trace log identifier indicated by <i>trid</i>, and all of its associated resources. If there is no valid trace log pointed to by the <i>trid</i>, this function shall fail.</p>
<p>The <i>posix_trace_open</i>() function shall allocate the necessary resources and establish the connection between a trace log identified by the <i>file_desc</i> argument and a trace stream identifier identified by the object pointed to by the <i>trid</i> argument. The <i>file_desc</i> argument should be a valid open file descriptor that corresponds to a trace log. The <i>file_desc</i> argument shall be open for reading. The current trace event timestamp, which specifies the timestamp of the trace event that will be read by the next call to <i>posix_trace_getnext_event</i>(), shall be set to the timestamp of the oldest trace event recorded in the trace log identified by <i>trid</i>.</p>
<p>The <i>posix_trace_open</i>() function shall return a trace stream identifier in the variable pointed to by the <i>trid</i> argument, that may only be used by the following functions:</p>
<table> <tr> <td><i>posix_trace_close</i>() <i>posix_trace_eventid_equal</i>() <i>posix_trace_eventid_get_name</i>() <i>posix_trace_eventtypelist_getnext_id</i>() <i>posix_trace_eventtypelist_rewind</i>()</td> <td><i>posix_trace_get_attr</i>() <i>posix_trace_get_status</i>() <i>posix_trace_getnext_event</i>() <i>posix_trace_rewind</i>()</td> </tr>
</table><p>In particular, notice that the operations normally used by a trace controller process, such as <i>posix_trace_start</i>(), <i>posix_trace_stop</i>(), or <i>posix_trace_shutdown</i>(), cannot be invoked using the trace stream identifier returned by the <i>posix_trace_open</i>() function.</p>
<p>The <i>posix_trace_rewind</i>() function shall reset the current trace event timestamp, which specifies the timestamp of the trace event that will be read by the next call to <i>posix_trace_getnext_event</i>(), to the timestamp of the oldest trace event recorded in the trace log identified by <i>trid</i>.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>If successful, the <i>posix_trace_open</i>() function stores the trace stream identifier value in the object pointed to by <i>trid</i>.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_open</i>() function shall fail if:</p>
<dl> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal and thus no trace log was opened.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The object pointed to by <i>file_desc</i> does not correspond to a valid trace log.</dd>
</dl>
<p>The <i>posix_trace_close</i>() and <i>posix_trace_rewind</i>() functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The object pointed to by <i>trid</i> does not correspond to a valid trace log.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_close</i>(), <i>posix_trace_open</i>(), and <i>posix_trace_rewind</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>posix_trace_get_attr</i>()</i>, <i><i>posix_trace_get_filter</i>()</i>, <i><i>posix_trace_getnext_event</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
