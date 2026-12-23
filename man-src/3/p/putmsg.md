---
title: "putmsg(3)"
name: "putmsg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-putmsg/"
description: "putmsg, putpmsg – send a message on a STREAM (STREAMS)"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>putmsg, putpmsg – send a message on a STREAM (<b>STREAMS</b>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stropts.h&gt;
int putmsg(int fildes, const struct strbuf *ctlptr,
    const struct strbuf *dataptr, int flags);
int putpmsg(int fildes, const struct strbuf *ctlptr,
    const struct strbuf *dataptr, int band, int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>putmsg</i>() function shall create a message from a process buffer(s) and send the message to a STREAMS file. The message may contain either a data part, a control part, or both. The data and control parts are distinguished by placement in separate buffers, as described below. The semantics of each part are defined by the STREAMS module that receives the message.</p>
<p>The <i>putpmsg</i>() function is equivalent to <i>putmsg</i>(), except that the process can send messages in different priority bands. Except where noted, all requirements on <i>putmsg</i>() also pertain to <i>putpmsg</i>().</p>
<p>The <i>fildes</i> argument specifies a file descriptor referencing an open STREAM. The <i>ctlptr</i> and <i>dataptr</i> arguments each point to a <b>strbuf</b> structure.</p>
<p>The <i>ctlptr</i> argument points to the structure describing the control part, if any, to be included in the message. The <i>buf</i> member in the <b>strbuf</b> structure points to the buffer where the control information resides, and the <i>len</i> member indicates the number of bytes to be sent. The <i>maxlen</i> member is not used by <i>putmsg</i>(). In a similar manner, the argument <i>dataptr</i> specifies the data, if any, to be included in the message. The <i>flags</i> argument indicates what type of message should be sent and is described further below.</p>
<p>To send the data part of a message, the application shall ensure that <i>dataptr</i> is not a null pointer and the <i>len</i> member of <i>dataptr</i> is 0 or greater. To send the control part of a message, the application shall ensure that the corresponding values are set for <i>ctlptr</i>. No data (control) part shall be sent if either <i>dataptr</i>(<i>ctlptr</i>) is a null pointer or the <i>len</i> member of <i>dataptr</i>(<i>ctlptr</i>) is set to -1.</p>
<p>For <i>putmsg</i>(), if a control part is specified and <i>flags</i> is set to RS_HIPRI, a high priority message shall be sent. If no control part is specified, and <i>flags</i> is set to RS_HIPRI, <i>putmsg</i>() shall fail and set <i>errno</i> to <b>[EINVAL]</b>. If <i>flags</i> is set to 0, a normal message (priority band equal to 0) shall be sent. If a control part and data part are not specified and <i>flags</i> is set to 0, no message shall be sent and 0 shall be returned.</p>
<p>For <i>putpmsg</i>(), the flags are different. The <i>flags</i> argument is a bitmask with the following mutually-exclusive flags defined: MSG_HIPRI and MSG_BAND. If <i>flags</i> is set to 0, <i>putpmsg</i>() shall fail and set <i>errno</i> to <b>[EINVAL]</b>. If a control part is specified and <i>flags</i> is set to MSG_HIPRI and <i>band</i> is set to 0, a high-priority message shall be sent. If <i>flags</i> is set to MSG_HIPRI and either no control part is specified or <i>band</i> is set to a non-zero value, <i>putpmsg</i>() shall fail and set <i>errno</i> to <b>[EINVAL]</b>. If <i>flags</i> is set to MSG_BAND, then a message shall be sent in the priority band specified by <i>band</i>. If a control part and data part are not specified and <i>flags</i> is set to MSG_BAND, no message shall be sent and 0 shall be returned. <br/>
</p>
<p>The <i>putmsg</i>() function shall block if the STREAM write queue is full due to internal flow control conditions, with the following exceptions:</p>
<dl> 
<dt> *</dt> 
<dd>For high-priority messages, <i>putmsg</i>() shall not block on this condition and continues processing the message.</dd> 
<dt> *</dt> 
<dd>For other messages, <i>putmsg</i>() shall not block but shall fail when the write queue is full and O_NONBLOCK is set.</dd>
</dl>
<p>The <i>putmsg</i>() function shall also block, unless prevented by lack of internal resources, while waiting for the availability of message blocks in the STREAM, regardless of priority or whether O_NONBLOCK has been specified. No partial message shall be sent.</p> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>putmsg</i>() and <i>putpmsg</i>() shall return 0; otherwise, they shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>putmsg</i>() and <i>putpmsg</i>() functions shall fail if:</p>
<dl> 
<dt><b>EAGAIN</b></dt> 
<dd>A non-priority message was specified, the O_NONBLOCK flag is set, and the STREAM write queue is full due to internal flow control conditions; or buffers could not be allocated for the message that was to be created.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>fildes</i> is not a valid file descriptor open for writing.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught during <i>putmsg</i>().</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An undefined value is specified in <i>flags</i>, or <i>flags</i> is set to RS_HIPRI or MSG_HIPRI and no control part is supplied, or the STREAM or multiplexer referenced by <i>fildes</i> is linked (directly or indirectly) downstream from a multiplexer, or <i>flags</i> is set to MSG_HIPRI and <i>band</i> is non-zero (for <i>putpmsg</i>() only).</dd> 
<dt><b>ENOSR</b></dt> 
<dd>Buffers could not be allocated for the message that was to be created due to insufficient STREAMS memory resources.</dd> 
<dt><b>ENOSTR</b></dt> 
<dd>A STREAM is not associated with <i>fildes</i>.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>A hangup condition was generated downstream for the specified STREAM.</dd> 
<dt><b>EPIPE</b> or <b>EIO</b></dt> 
<dd>The <i>fildes</i> argument refers to a STREAMS-based pipe and the other end of the pipe is closed. A SIGPIPE signal is generated for the calling thread.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>The size of the data part of the message does not fall within the range specified by the maximum and minimum packet sizes of the topmost STREAM module. This value is also returned if the control part of the message is larger than the maximum configured size of the control part of a message, or if the data part of a message is larger than the maximum configured size of the data part of a message.</dd>
</dl>
<p>In addition, <i>putmsg</i>() and <i>putpmsg</i>() shall fail if the STREAM head had processed an asynchronous error before the call. In this case, the value of <i>errno</i> does not reflect the result of <i>putmsg</i>() or <i>putpmsg</i>(), but reflects the prior error. <br/>
</p>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Sending a High-Priority Message</h3>
<p>The value of <i>fd</i> is assumed to refer to an open STREAMS file. This call to <i>putmsg</i>() does the following:</p>
<dl> 
<dt> 1.</dt> 
<dd>Creates a high-priority message with a control part and a data part, using the buffers pointed to by <i>ctrlbuf</i> and <i>databuf</i>, respectively.</dd> 
<dt> 2.</dt> 
<dd>Sends the message to the STREAMS file identified by <i>fd</i>.  </dd>
</dl> <pre>#include &lt;stropts.h&gt;
#include &lt;string.h&gt;
...
int fd;
char *ctrlbuf = &quot;This is the control part&quot;;
char *databuf = &quot;This is the data part&quot;;
struct strbuf ctrl;
struct strbuf data;
int ret;</pre>
<pre>ctrl.buf = ctrlbuf;
ctrl.len = strlen(ctrlbuf);</pre>
<pre>data.buf = databuf;
data.len = strlen(databuf);</pre>
<pre>ret = putmsg(fd, &amp;ctrl, &amp;data, MSG_HIPRI);</pre> <h3>Using putpmsg()</h3>
<p>This example has the same effect as the previous example. In this example, however, the <i>putpmsg</i>() function creates and sends the message to the STREAMS file.</p>
 <pre>#include &lt;stropts.h&gt;
#include &lt;string.h&gt;
...
int fd;
char *ctrlbuf = &quot;This is the control part&quot;;
char *databuf = &quot;This is the data part&quot;;
struct strbuf ctrl;
struct strbuf data;
int ret;</pre>
<pre>ctrl.buf = ctrlbuf;
ctrl.len = strlen(ctrlbuf);</pre>
<pre>data.buf = databuf;
data.len = strlen(databuf);</pre>
<pre>ret = putpmsg(fd, &amp;ctrl, &amp;data, 0, MSG_HIPRI);</pre> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>The <i>putmsg</i>() and <i>putpmsg</i>() functions may be removed in a future version.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.6</i>, <i>STREAMS</i>, <i><i>getmsg</i>()</i>, <i><i>poll</i>()</i>, <i><i>read</i>()</i>, <i><i>write</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i><b>&lt;stropts.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
