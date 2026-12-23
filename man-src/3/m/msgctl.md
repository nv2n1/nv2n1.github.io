---
title: "msgctl(3)"
name: "msgctl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msgctl/"
description: "msgctl – XSI message control operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>msgctl – XSI message control operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
int msgctl(int msqid, int cmd, struct msqid_ds *buf);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>msgctl</i>() function operates on XSI message queues (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>msgctl</i>() function shall provide message control operations as specified by <i>cmd</i>. The following values for <i>cmd</i>, and the message control operations they specify, are:</p>
<dl> 
<dt>IPC_STAT</dt> 
<dd>Place the current value of each member of the <b>msqid_ds</b> data structure associated with <i>msqid</i> into the structure pointed to by <i>buf</i>. The contents of this structure are defined in <i>&lt;sys/msg.h&gt;</i>.</dd> 
<dt>IPC_SET</dt> 
<dd>Set the value of the following members of the <b>msqid_ds</b> data structure associated with <i>msqid</i> to the corresponding value found in the structure pointed to by <i>buf</i>:</dd>
</dl>  <pre>msg_perm.uid
msg_perm.gid
msg_perm.mode
msg_qbytes</pre> <p>Also, the <i>msg_ctime</i> timestamp shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</p>
<p>IPC_SET can only be executed by a process with appropriate privileges or that has an effective user ID equal to the value of <b>msg_perm.cuid</b> or <b>msg_perm.uid</b> in the <b>msqid_ds</b> data structure associated with <i>msqid</i>. Only a process with appropriate privileges can raise the value of <b>msg_qbytes</b>.</p> <dl> 
<dt>IPC_RMID</dt> 
<dd>Remove the message queue identifier specified by <i>msqid</i> from the system and destroy the message queue and <b>msqid_ds</b> data structure associated with it. IPC_RMD can only be executed by a process with appropriate privileges or one that has an effective user ID equal to the value of <b>msg_perm.cuid</b> or <b>msg_perm.uid</b> in the <b>msqid_ds</b> data structure associated with <i>msqid</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>msgctl</i>() shall return 0; otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>msgctl</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The argument <i>cmd</i> is IPC_STAT and the calling process does not have read permission; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>msqid</i> is not a valid message queue identifier; or the value of <i>cmd</i> is not a valid command.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>cmd</i> is IPC_RMID or IPC_SET and the effective user ID of the calling process is not equal to that of a process with appropriate privileges and it is not equal to the value of <b>msg_perm.cuid</b> or <b>msg_perm.uid</b> in the data structure associated with <i>msqid</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>cmd</i> is IPC_SET, an attempt is being made to increase to the value of <b>msg_qbytes</b>, and the effective user ID of the calling process does not have appropriate privileges.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication (IPC). Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>mq_close</i>()</i>, <i><i>mq_getattr</i>()</i>, <i><i>mq_notify</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>mq_setattr</i>()</i>, <i><i>mq_unlink</i>()</i>, <i><i>msgget</i>()</i>, <i><i>msgrcv</i>()</i>, <i><i>msgsnd</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>, <i><b>&lt;sys_msg.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
