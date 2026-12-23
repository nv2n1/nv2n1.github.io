---
title: "msgrcv(3)"
name: "msgrcv"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msgrcv/"
description: "msgrcv – XSI message receive operation"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>msgrcv – XSI message receive operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
ssize_t msgrcv(int msqid, void *msgp, size_t msgsz, long msgtyp,
    int msgflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>msgrcv</i>() function operates on XSI message queues (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>msgrcv</i>() function shall read a message from the queue associated with the message queue identifier specified by <i>msqid</i> and place it in the user-defined buffer pointed to by <i>msgp</i>.</p>
<p>The application shall ensure that the argument <i>msgp</i> points to a user-defined buffer that contains first a field of type <b>long</b> specifying the type of the message, and then a data portion that holds the data bytes of the message. The structure below is an example of what this user-defined buffer might look like:</p>
 <pre>struct mymsg {
    long    mtype;     /* Message type. */
    char    mtext[1];  /* Message text. */
}</pre> <p>The structure member <i>mtype</i> is the received message's type as specified by the sending process.</p>
<p>The structure member <i>mtext</i> is the text of the message.</p>
<p>The argument <i>msgsz</i> specifies the size in bytes of <i>mtext</i>. The received message shall be truncated to <i>msgsz</i> bytes if it is larger than <i>msgsz</i> and (<i>msgflg</i> &amp; MSG_NOERROR) is non-zero. The truncated part of the message shall be lost and no indication of the truncation shall be given to the calling process.</p>
<p>If the value of <i>msgsz</i> is greater than {SSIZE_MAX}, the result is implementation-defined.</p>
<p>The argument <i>msgtyp</i> specifies the type of message requested as follows:</p>
<dl> 
<dt> *</dt> 
<dd>If <i>msgtyp</i> is 0, the first message on the queue shall be received.</dd> 
<dt> *</dt> 
<dd>If <i>msgtyp</i> is greater than 0, the first message of type <i>msgtyp</i> shall be received.</dd> 
<dt> *</dt> 
<dd>If <i>msgtyp</i> is less than 0, the first message of the lowest type that is less than or equal to the absolute value of <i>msgtyp</i> shall be received.</dd>
</dl>
<p>The argument <i>msgflg</i> specifies the action to be taken if a message of the desired type is not on the queue. These are as follows:</p>
<dl> 
<dt> *</dt> 
<dd>If (<i>msgflg</i> &amp; IPC_NOWAIT) is non-zero, the calling thread shall return immediately with a return value of -1 and <i>errno</i> set to <b>[ENOMSG]</b>.</dd> 
<dt> *</dt> 
<dd>If (<i>msgflg</i> &amp; IPC_NOWAIT) is 0, the calling thread shall suspend execution until one of the following occurs:</dd>
</dl> <dl> 
<dt>--</dt> 
<dd>A message of the desired type is placed on the queue.</dd> 
<dt>--</dt> 
<dd>The message queue identifier <i>msqid</i> is removed from the system; when this occurs, <i>errno</i> shall be set to <b>[EIDRM]</b> and -1 shall be returned.</dd> 
<dt>--</dt> 
<dd>The calling thread receives a signal that is to be caught; in this case a message is not received and the calling thread resumes execution in the manner prescribed in <i><i>sigaction</i>()</i>.</dd>
</dl> <p>Upon successful completion, the following actions are taken with respect to the data structure associated with <i>msqid</i>:</p>
<dl> 
<dt> *</dt> 
<dd><b>msg_qnum</b> shall be decremented by 1.</dd> 
<dt> *</dt> 
<dd><b>msg_lrpid</b> shall be set to the process ID of the calling process.</dd> 
<dt> *</dt> 
<dd><b>msg_rtime</b> shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>msgrcv</i>() shall return a value equal to the number of bytes actually placed into the buffer <i>mtext</i>. Otherwise, no message shall be received, <i>msgrcv</i>() shall return -1, and <i>errno</i> shall be set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>msgrcv</i>() function shall fail if:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The value of <i>mtext</i> is greater than <i>msgsz</i> and (<i>msgflg</i> &amp; MSG_NOERROR) is 0.</dd> 
<dt><b>EACCES</b></dt> 
<dd>Operation permission is denied to the calling process; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The message queue identifier <i>msqid</i> is removed from the system.</dd> 
<dt><b>EINTR</b></dt> 
<dd>The <i>msgrcv</i>() function was interrupted by a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>msqid</i> is not a valid message queue identifier.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd>The queue does not contain a message of the desired type and (<i>msgflg</i> &amp; IPC_NOWAIT) is non-zero.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2> <h3>Receiving a Message</h3>
<p>The following example receives the first message on the queue (based on the value of the <i>msgtyp</i> argument, 0). The queue is identified by the <i>msqid</i> argument (assuming that the value has previously been set). This call specifies that an error should be reported if no message is available, but not if the message is too large. The message size is calculated directly using the <i>sizeof</i> operator.</p>
 <pre>#include &lt;sys/msg.h&gt;
...
int result;
int msqid;
struct message {
    long type;
    char text[20];
} msg;
long msgtyp = 0;
...
result = msgrcv(msqid, (void *) &amp;msg, sizeof(msg.text),
         msgtyp, MSG_NOERROR | IPC_NOWAIT);</pre> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication (IPC). Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>mq_close</i>()</i>, <i><i>mq_getattr</i>()</i>, <i><i>mq_notify</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>mq_setattr</i>()</i>, <i><i>mq_unlink</i>()</i>, <i><i>msgctl</i>()</i>, <i><i>msgget</i>()</i>, <i><i>msgsnd</i>()</i>, <i><i>sigaction</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>, <i><b>&lt;sys_msg.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
