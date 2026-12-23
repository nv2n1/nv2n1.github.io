---
title: "msgsnd(3)"
name: "msgsnd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msgsnd/"
description: "msgsnd – XSI message send operation"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>msgsnd – XSI message send operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
int msgsnd(int msqid, const void *msgp, size_t msgsz, int msgflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>msgsnd</i>() function operates on XSI message queues (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>msgsnd</i>() function shall send a message to the queue associated with the message queue identifier specified by <i>msqid</i>.</p>
<p>The application shall ensure that the argument <i>msgp</i> points to a user-defined buffer that contains first a field of type <b>long</b> specifying the type of the message, and then a data portion that holds the data bytes of the message. The structure below is an example of what this user-defined buffer might look like:</p>
 <pre>struct mymsg {
    long   mtype;       /* Message type. */
    char   mtext[1];    /* Message text. */
}</pre> <p>The structure member <i>mtype</i> is a non-zero positive type <b>long</b> that can be used by the receiving process for message selection.</p>
<p>The structure member <i>mtext</i> is any text of length <i>msgsz</i> bytes. The argument <i>msgsz</i> can range from 0 to a system-imposed maximum.</p>
<p>The argument <i>msgflg</i> specifies the action to be taken if one or more of the following is true:</p>
<dl> 
<dt> *</dt> 
<dd>The number of bytes already on the queue is equal to <b>msg_qbytes</b>; see <i>&lt;sys/msg.h&gt;</i>.</dd> 
<dt> *</dt> 
<dd>The total number of messages on all queues system-wide is equal to the system-imposed limit.</dd>
</dl>
<p>These actions are as follows:</p>
<dl> 
<dt> *</dt> 
<dd>If (<i>msgflg</i> &amp; IPC_NOWAIT) is non-zero, the message shall not be sent and the calling thread shall return immediately.</dd> 
<dt> *</dt> 
<dd>If (<i>msgflg</i> &amp; IPC_NOWAIT) is 0, the calling thread shall suspend execution until one of the following occurs:</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>The condition responsible for the suspension no longer exists, in which case the message is sent.</dd> 
<dt>--</dt> 
<dd>The message queue identifier <i>msqid</i> is removed from the system; when this occurs, <i>errno</i> shall be set to <b>[EIDRM]</b> and -1 shall be returned.</dd> 
<dt>--</dt> 
<dd>The calling thread receives a signal that is to be caught; in this case the message is not sent and the calling thread resumes execution in the manner prescribed in <i><i>sigaction</i>()</i>.</dd>
</dl><p>Upon successful completion, the following actions are taken with respect to the data structure associated with <i>msqid</i>; see <i>&lt;sys/msg.h&gt;</i>:</p>
<dl> 
<dt> *</dt> 
<dd><b>msg_qnum</b> shall be incremented by 1.</dd> 
<dt> *</dt> 
<dd><b>msg_lspid</b> shall be set to the process ID of the calling process.</dd> 
<dt> *</dt> 
<dd><b>msg_stime</b> shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>msgsnd</i>() shall return 0; otherwise, no message shall be sent, <i>msgsnd</i>() shall return -1, and <i>errno</i> shall be set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>msgsnd</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>Operation permission is denied to the calling process; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The message cannot be sent for one of the reasons cited above and (<i>msgflg</i> &amp; IPC_NOWAIT) is non-zero.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The message queue identifier <i>msqid</i> is removed from the system.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>msgsnd</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>msqid</i> is not a valid message queue identifier, or the value of <i>mtype</i> is less than 1; or the value of <i>msgsz</i> is greater than the system-imposed limit.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Sending a Message</h3>
<p>The following example sends a message to the queue identified by the <i>msqid</i> argument (assuming that value has previously been set). This call specifies that an error should be reported if no message is available. The message size is calculated directly using the <i>sizeof</i> operator.</p>
 <pre>#include &lt;sys/msg.h&gt;
...
int result;
int msqid;
struct message {
    long type;
    char text[20];
} msg;</pre>
<pre>msg.type = 1;
strcpy(msg.text, &quot;This is message 1&quot;);
...
result = msgsnd(msqid, (void *) &amp;msg, sizeof(msg.text), IPC_NOWAIT);</pre> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication (IPC). Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>mq_close</i>()</i>, <i><i>mq_getattr</i>()</i>, <i><i>mq_notify</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>mq_setattr</i>()</i>, <i><i>mq_unlink</i>()</i>, <i><i>msgctl</i>()</i>, <i><i>msgget</i>()</i>, <i><i>msgrcv</i>()</i>, <i><i>sigaction</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>, <i><b>&lt;sys_msg.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
