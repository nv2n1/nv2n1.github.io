---
title: "posix_trace_create(3)"
name: "posix_trace_create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_create/"
description: "posix_trace_create, posix_trace_create_withlog, posix_trace_flush, posix_trace_shutdown – trace stream initialization, flush, and shutdown from a process (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_create, posix_trace_create_withlog, posix_trace_flush, posix_trace_shutdown – trace stream initialization, flush, and shutdown from a process (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;trace.h&gt;
int posix_trace_create(pid_t pid,
    const trace_attr_t *restrict attr,
    trace_id_t *restrict trid);
int posix_trace_create_withlog(pid_t pid,
    const trace_attr_t *restrict attr, int file_desc,
    trace_id_t *restrict trid);
int posix_trace_flush(trace_id_t trid);
int posix_trace_shutdown(trace_id_t trid);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_create</i>() function shall create an active trace stream. It allocates all the resources needed by the trace stream being created for tracing the process specified by <i>pid</i> in accordance with the <i>attr</i> argument. The <i>attr</i> argument represents the initial attributes of the trace stream and shall have been initialized by the function <i>posix_trace_attr_init</i>() prior to the <i>posix_trace_create</i>() call. If the argument <i>attr</i> is NULL, the default attributes shall be used. The <i>attr</i> attributes object shall be manipulated through a set of functions described in the <i>posix_trace_attr</i> family of functions. If the attributes of the object pointed to by <i>attr</i> are modified later, the attributes of the trace stream shall not be affected. The <i>creation-time</i> attribute of the newly created trace stream shall be set to the value of the system clock, if the Timers option is not supported, or to the value of the CLOCK_REALTIME clock, if the Timers option is supported.</p>
<p>The <i>pid</i> argument represents the target process to be traced. If the process executing this function does not have appropriate privileges to trace the process identified by <i>pid</i>, an error shall be returned. If the <i>pid</i> argument is zero, the calling process shall be traced.</p>
<p>The <i>posix_trace_create</i>() function shall store the trace stream identifier of the new trace stream in the object pointed to by the <i>trid</i> argument. This trace stream identifier shall be used in subsequent calls to control tracing. The <i>trid</i> argument may only be used by the following functions:</p>
<table> <tr> <td><i>posix_trace_clear</i>() <i>posix_trace_eventid_equal</i>() <i>posix_trace_eventid_get_name</i>() <i>posix_trace_eventtypelist_getnext_id</i>() <i>posix_trace_eventtypelist_rewind</i>() <i>posix_trace_get_attr</i>() <i>posix_trace_get_status</i>()</td> <td><i>posix_trace_getnext_event</i>() <i>posix_trace_shutdown</i>() <i>posix_trace_start</i>() <i>posix_trace_stop</i>() <i>posix_trace_timedgetnext_event</i>() <i>posix_trace_trid_eventid_open</i>() <i>posix_trace_trygetnext_event</i>()</td> </tr>
</table><p>If the Trace Event Filter option is supported, the following additional functions may use the <i>trid</i> argument:</p>
<table> <tr> <td><i>posix_trace_get_filter</i>()</td> <td><i>posix_trace_set_filter</i>()</td> </tr>
</table>
<p>In particular, notice that the operations normally used by a trace analyzer process, such as <i>posix_trace_rewind</i>() or <i>posix_trace_close</i>(), cannot be invoked using the trace stream identifier returned by the <i>posix_trace_create</i>() function.</p>
<p>A trace stream shall be created in a suspended state. If the Trace Event Filter option is supported, its trace event type filter shall be empty.</p>
<p>The <i>posix_trace_create</i>() function may be called multiple times from the same or different processes, with the system-wide limit indicated by the runtime invariant value {TRACE_SYS_MAX}, which has the minimum value {_POSIX_TRACE_SYS_MAX}.</p>
<p>The trace stream identifier returned by the <i>posix_trace_create</i>() function in the argument pointed to by <i>trid</i> is valid only in the process that made the function call. If it is used from another process, that is a child process, in functions defined in POSIX.1‐2008, these functions shall return with the error <b>[EINVAL]</b>.</p>
<p>The <i>posix_trace_create_withlog</i>() function shall be equivalent to <i>posix_trace_create</i>(), except that it associates a trace log with this stream. The <i>file_desc</i> argument shall be the file descriptor designating the trace log destination. The function shall fail if this file descriptor refers to a file with a file type that is not compatible with the log policy associated with the trace log. The list of the appropriate file types that are compatible with each log policy is implementation-defined.</p>
<p>The <i>posix_trace_create_withlog</i>() function shall return in the parameter pointed to by <i>trid</i> the trace stream identifier, which uniquely identifies the newly created trace stream, and shall be used in subsequent calls to control tracing. The <i>trid</i> argument may only be used by the following functions:</p>
<table> <tr> <td><i>posix_trace_clear</i>() <i>posix_trace_eventid_equal</i>() <i>posix_trace_eventid_get_name</i>() <i>posix_trace_eventtypelist_getnext_id</i>() <i>posix_trace_eventtypelist_rewind</i>() <i>posix_trace_flush</i>() <i>posix_trace_get_attr</i>()</td> <td><i>posix_trace_get_status</i>() <i>posix_trace_getnext_event</i>() <i>posix_trace_shutdown</i>() <i>posix_trace_start</i>() <i>posix_trace_stop</i>() <i>posix_trace_timedgetnext_event</i>() <i>posix_trace_trid_eventid_open</i>()</td> </tr>
</table><p>If the Trace Event Filter option is supported, the following additional functions may use the <i>trid</i> argument:</p>
<table> <tr> <td><i>posix_trace_get_filter</i>()</td> <td><i>posix_trace_set_filter</i>()</td> </tr>
</table>
<p>In particular, notice that the operations normally used by a trace analyzer process, such as <i>posix_trace_rewind</i>() or <i>posix_trace_close</i>(), cannot be invoked using the trace stream identifier returned by the <i>posix_trace_create_withlog</i>() function.</p>
<p>The <i>posix_trace_flush</i>() function shall initiate a flush operation which copies the contents of the trace stream identified by the argument <i>trid</i> into the trace log associated with the trace stream at the creation time. If no trace log has been associated with the trace stream pointed to by <i>trid</i>, this function shall return an error. The termination of the flush operation can be polled by the <i>posix_trace_get_status</i>() function. During the flush operation, it shall be possible to trace new trace events up to the point when the trace stream becomes full. After flushing is completed, the space used by the flushed trace events shall be available for tracing new trace events.</p>
<p>If flushing the trace stream causes the resulting trace log to become full, the trace log full policy shall be applied. If the trace <i>log-full-policy</i> attribute is set, the following occurs:</p>
<dl> 
<dt>POSIX_TRACE_UNTIL_FULL</dt> 
<dd>The trace events that have not yet been flushed shall be discarded.</dd> 
<dt>POSIX_TRACE_LOOP</dt> 
<dd>The trace events that have not yet been flushed shall be written to the beginning of the trace log, overwriting previous trace events stored there.</dd> 
<dt>POSIX_TRACE_APPEND</dt> 
<dd>The trace events that have not yet been flushed shall be appended to the trace log.</dd>
</dl>
<p>The <i>posix_trace_shutdown</i>() function shall stop the tracing of trace events in the trace stream identified by <i>trid</i>, as if <i>posix_trace_stop</i>() had been invoked. The <i>posix_trace_shutdown</i>() function shall free all the resources associated with the trace stream.</p>
<p>The <i>posix_trace_shutdown</i>() function shall not return until all the resources associated with the trace stream have been freed. When the <i>posix_trace_shutdown</i>() function returns, the <i>trid</i> argument becomes an invalid trace stream identifier. A call to this function shall unconditionally deallocate the resources regardless of whether all trace events have been retrieved by the analyzer process. Any thread blocked on one of the <i>trace_getnext_event</i>() functions (which specified this <i>trid</i>) before this call is unblocked with the error <b>[EINVAL]</b>.</p>
<p>If the process exits, invokes a member of the <i>exec</i> family of functions, or is terminated, the trace streams that the process had created and that have not yet been shut down, shall be automatically shut down as if an explicit call were made to the <i>posix_trace_shutdown</i>() function.</p>
<p>For an active trace stream with log, when the <i>posix_trace_shutdown</i>() function is called, all trace events that have not yet been flushed to the trace log shall be flushed, as in the <i>posix_trace_flush</i>() function, and the trace log shall be closed.</p>
<p>When a trace log is closed, all the information that may be retrieved later from the trace log through the trace interface shall have been written to the trace log. This information includes the trace attributes, the list of trace event types (with the mapping between trace event names and trace event type identifiers), and the trace status.</p>
<p>In addition, unspecified information shall be written to the trace log to allow detection of a valid trace log during the <i>posix_trace_open</i>() operation.</p>
<p>The <i>posix_trace_shutdown</i>() function shall not return until all trace events have been flushed.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>The <i>posix_trace_create</i>() and <i>posix_trace_create_withlog</i>() functions store the trace stream identifier value in the object pointed to by <i>trid</i>, if successful.</p> <h2>ERRORS</h2>
<p>The <i>posix_trace_create</i>() and <i>posix_trace_create_withlog</i>() functions shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>No more trace streams can be started now. {TRACE_SYS_MAX} has been exceeded.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The operation was interrupted by a signal. No trace stream was created.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One or more of the trace parameters specified by the <i>attr</i> parameter is invalid.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The implementation does not currently have sufficient memory to create the trace stream with the specified parameters.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have appropriate privileges to trace the process specified by <i>pid</i>.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>The <i>pid</i> argument does not refer to an existing process.</dd>
</dl>
<p>The <i>posix_trace_create_withlog</i>() function shall fail if:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>file_desc</i> argument is not a valid file descriptor open for writing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>file_desc</i> argument refers to a file with a file type that does not support the log policy associated with the trace log.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>No space left on device. The device corresponding to the argument <i>file_desc</i> does not contain the space required to create this trace log.</dd>
</dl>
<p>The <i>posix_trace_flush</i>() and <i>posix_trace_shutdown</i>() functions shall fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of the <i>trid</i> argument does not correspond to an active trace stream with log.</dd> 
<dt><b>EFBIG</b></dt> 
<dd>The trace log file has attempted to exceed an implementation-defined maximum file size.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>No space left on device.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>posix_trace_create</i>(), <i>posix_trace_create_withlog</i>(), <i>posix_trace_flush</i>(), and <i>posix_trace_shutdown</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>clock_getres</i>()</i>, <i><i>exec</i></i>, <i><i>posix_trace_attr_destroy</i>()</i>, <i><i>posix_trace_clear</i>()</i>, <i><i>posix_trace_close</i>()</i>, <i><i>posix_trace_eventid_equal</i>()</i>, <i><i>posix_trace_eventtypelist_getnext_id</i>()</i>, <i><i>posix_trace_get_attr</i>()</i>, <i><i>posix_trace_get_filter</i>()</i>, <i><i>posix_trace_getnext_event</i>()</i>, <i><i>posix_trace_start</i>()</i>, <i><i>posix_trace_start</i>()</i>, <i><i>time</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;sys_types.h&gt;</b></i>, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
