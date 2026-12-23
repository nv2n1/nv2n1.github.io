---
title: "posix_trace_attr_getinherited(3)"
name: "posix_trace_attr_getinherited"
section: "3"
letter: "p"
url: "/docs/linux/man/3-posix_trace_attr_getinherited/"
description: "posix_trace_attr_getinherited, posix_trace_attr_getlogfullpolicy, posix_trace_attr_getstreamfullpolicy, posix_trace_attr_setinherited, posix_trace_attr_setlogfullpolicy, posix_trace_attr_setstreamfullpolicy – retrieve and set the behavior of a trace stream (TRACING)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>posix_trace_attr_getinherited, posix_trace_attr_getlogfullpolicy, posix_trace_attr_getstreamfullpolicy, posix_trace_attr_setinherited, posix_trace_attr_setlogfullpolicy, posix_trace_attr_setstreamfullpolicy – retrieve and set the behavior of a trace stream (<b>TRACING</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;trace.h&gt;
int posix_trace_attr_getinherited(const trace_attr_t *restrict attr,
    int *restrict inheritancepolicy);
int posix_trace_attr_getlogfullpolicy(const trace_attr_t *restrict attr,
    int *restrict logpolicy);
int posix_trace_attr_getstreamfullpolicy(const trace_attr_t *restrict
    attr, int *restrict streampolicy);
int posix_trace_attr_setinherited(trace_attr_t *attr,
    int inheritancepolicy);
int posix_trace_attr_setlogfullpolicy(trace_attr_t *attr,
    int logpolicy);
int posix_trace_attr_setstreamfullpolicy(trace_attr_t *attr,
    int streampolicy);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>posix_trace_attr_getinherited</i>() and <i>posix_trace_attr_setinherited</i>() functions, respectively, shall get and set the inheritance policy stored in the <i>inheritance</i> attribute for traced processes across the <i>fork</i>() and <i>spawn</i>() operations. The <i>inheritance</i> attribute of the attributes object pointed to by the <i>attr</i> argument shall be set to one of the following values defined by manifest constants in the <i>&lt;trace.h&gt;</i> header:</p>
<dl> 
<dt>POSIX_TRACE_CLOSE_FOR_CHILD</dt> 
<dd>After a <i>fork</i>() or <i>spawn</i>() operation, the child shall not be traced, and tracing of the parent shall continue.</dd> 
<dt>POSIX_TRACE_INHERITED</dt> 
<dd>After a <i>fork</i>() or <i>spawn</i>() operation, if the parent is being traced, its child shall be concurrently traced using the same trace stream.</dd>
</dl>
<p>The default value for the <i>inheritance</i> attribute is POSIX_TRACE_CLOSE_FOR_CHILD.</p>
<p>The <i>posix_trace_attr_getlogfullpolicy</i>() and <i>posix_trace_attr_setlogfullpolicy</i>() functions, respectively, shall get and set the trace log full policy stored in the <i>log-full-policy</i> attribute of the attributes object pointed to by the <i>attr</i> argument.</p>
<p>The <i>log-full-policy</i> attribute shall be set to one of the following values defined by manifest constants in the <i>&lt;trace.h&gt;</i> header:</p>
<dl> 
<dt>POSIX_TRACE_LOOP</dt> 
<dd>The trace log shall loop until the associated trace stream is stopped. This policy means that when the trace log gets full, the file system shall reuse the resources allocated to the oldest trace events that were recorded. In this way, the trace log will always contain the most recent trace events flushed.</dd> 
<dt>POSIX_TRACE_UNTIL_FULL</dt> 
<dd>The trace stream shall be flushed to the trace log until the trace log is full. This condition can be deduced from the <i>posix_log_full_status</i> member status (see the <b>posix_trace_status_info</b> structure defined in <i>&lt;trace.h&gt;</i>). The last recorded trace event shall be the POSIX_TRACE_STOP trace event.</dd> 
<dt>POSIX_TRACE_APPEND</dt> 
<dd>The associated trace stream shall be flushed to the trace log without log size limitation. If the application specifies POSIX_TRACE_APPEND, the implementation shall ignore the <i>log-max-size</i> attribute.</dd>
</dl>
<p>The default value for the <i>log-full-policy</i> attribute is POSIX_TRACE_LOOP.</p>
<p>The <i>posix_trace_attr_getstreamfullpolicy</i>() and <i>posix_trace_attr_setstreamfullpolicy</i>() functions, respectively, shall get and set the trace stream full policy stored in the <i>stream-full-policy</i> attribute of the attributes object pointed to by the <i>attr</i> argument.</p>
<p>The <i>stream-full-policy</i> attribute shall be set to one of the following values defined by manifest constants in the <i>&lt;trace.h&gt;</i> header:</p>
<dl> 
<dt>POSIX_TRACE_LOOP</dt> 
<dd>The trace stream shall loop until explicitly stopped by the <i>posix_trace_stop</i>() function. This policy means that when the trace stream is full, the trace system shall reuse the resources allocated to the oldest trace events recorded. In this way, the trace stream will always contain the most recent trace events recorded.</dd> 
<dt>POSIX_TRACE_UNTIL_FULL</dt> 
<dd>The trace stream will run until the trace stream resources are exhausted. Then the trace stream will stop. This condition can be deduced from <i>posix_stream_status</i> and <i>posix_stream_full_status</i> (see the <b>posix_trace_status_info</b> structure defined in <i>&lt;trace.h&gt;</i>). When this trace stream is read, a POSIX_TRACE_STOP trace event shall be reported after reporting the last recorded trace event. The trace system shall reuse the resources allocated to any trace events already reported—see the <i>posix_trace_getnext_event</i>(), <i>posix_trace_trygetnext_event</i>(), and <i>posix_trace_timedgetnext_event</i>() functions—or already flushed for an active trace stream with log if the Trace Log option is supported; see the <i>posix_trace_flush</i>() function. The trace system shall restart the trace stream when it is empty and may restart it sooner. A POSIX_TRACE_START trace event shall be reported before reporting the next recorded trace event.</dd> 
<dt>POSIX_TRACE_FLUSH</dt> 
<dd>If the Trace Log option is supported, this policy is identical to the POSIX_TRACE_UNTIL_FULL trace stream full policy except that the trace stream shall be flushed regularly as if <i>posix_trace_flush</i>() had been explicitly called. Defining this policy for an active trace stream without log shall be invalid.</dd>
</dl>
<p>The default value for the <i>stream-full-policy</i> attribute shall be POSIX_TRACE_LOOP for an active trace stream without log.</p>
<p>If the Trace Log option is supported, the default value for the <i>stream-full-policy</i> attribute shall be POSIX_TRACE_FLUSH for an active trace stream with log.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, these functions shall return a value of zero. Otherwise, they shall return the corresponding error number.</p>
<p>If successful, the <i>posix_trace_attr_getinherited</i>() function shall store the <i>inheritance</i> attribute value in the object pointed to by <i>inheritancepolicy</i>. Otherwise, the content of this object is undefined.</p>
<p>If successful, the <i>posix_trace_attr_getlogfullpolicy</i>() function shall store the <i>log-full-policy</i> attribute value in the object pointed to by <i>logpolicy</i>. Otherwise, the content of this object is undefined.</p>
<p>If successful, the <i>posix_trace_attr_getstreamfullpolicy</i>() function shall store the <i>stream-full-policy</i> attribute value in the object pointed to by <i>streampolicy</i>. Otherwise, the content of this object is undefined.</p> <h2>ERRORS</h2>
<p>These functions may fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value specified by at least one of the arguments is invalid.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The following functions:</p>
 <pre><i>posix_trace_attr_getinherited</i>()
<i>posix_trace_attr_getlogfullpolicy</i>()
<i>posix_trace_attr_getstreamfullpolicy</i>()
<i>posix_trace_attr_setinherited</i>()
<i>posix_trace_attr_setlogfullpolicy</i>()
<i>posix_trace_attr_setstreamfullpolicy</i>()</pre> <p>may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i><i>fork</i>()</i>, <i><i>posix_trace_attr_destroy</i>()</i>, <i><i>posix_trace_create</i>()</i>, <i><i>posix_trace_get_attr</i>()</i>, <i><i>posix_trace_getnext_event</i>()</i>, <i><i>posix_trace_start</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;trace.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
