---
title: "msgget(3)"
name: "msgget"
section: "3"
letter: "m"
url: "/docs/linux/man/3-msgget/"
description: "msgget – get the XSI message queue identifier"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>msgget – get the XSI message queue identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
int msgget(key_t key, int msgflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>msgget</i>() function operates on XSI message queues (see the Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>). It is unspecified whether this function interoperates with the realtime interprocess communication facilities defined in <i>Section 2.8</i>, <i>Realtime</i>.</p>
<p>The <i>msgget</i>() function shall return the message queue identifier associated with the argument <i>key</i>.</p>
<p>A message queue identifier, associated message queue, and data structure (see <i>&lt;sys/msg.h&gt;</i>), shall be created for the argument <i>key</i> if one of the following is true:</p>
<dl> 
<dt> *</dt> 
<dd>The argument <i>key</i> is equal to IPC_PRIVATE.</dd> 
<dt> *</dt> 
<dd>The argument <i>key</i> does not already have a message queue identifier associated with it, and (<i>msgflg</i> &amp; IPC_CREAT) is non-zero.</dd>
</dl>
<p>Upon creation, the data structure associated with the new message queue identifier shall be initialized as follows:</p>
<dl> 
<dt> *</dt> 
<dd><b>msg_perm.cuid</b>, <b>msg_perm.uid</b>, <b>msg_perm.cgid</b>, and <b>msg_perm.gid</b> shall be set to the effective user ID and effective group ID, respectively, of the calling process.</dd> 
<dt> *</dt> 
<dd>The low-order 9 bits of <b>msg_perm.mode</b> shall be set to the low-order 9 bits of <i>msgflg</i>.</dd> 
<dt> *</dt> 
<dd><b>msg_qnum</b>, <b>msg_lspid</b>, <b>msg_lrpid</b>, <b>msg_stime</b>, and <b>msg_rtime</b> shall be set to 0.</dd> 
<dt> *</dt> 
<dd><b>msg_ctime</b> shall be set to the current time, as described in <i>Section 2.7.1</i>, <i>IPC General Description</i>.</dd> 
<dt> *</dt> 
<dd><b>msg_qbytes</b> shall be set to the system limit.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, <i>msgget</i>() shall return a non-negative integer, namely a message queue identifier. Otherwise, it shall return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The <i>msgget</i>() function shall fail if:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A message queue identifier exists for the argument <i>key</i>, but operation permission as specified by the low-order 9 bits of <i>msgflg</i> would not be granted; see <i>Section 2.7</i>, <i>XSI Interprocess Communication</i>.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>A message queue identifier exists for the argument <i>key</i> but ((<i>msgflg</i> &amp; IPC_CREAT) &amp;&amp; (<i>msgflg</i> &amp; IPC_EXCL)) is non-zero.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>A message queue identifier does not exist for the argument <i>key</i> and (<i>msgflg</i> &amp; IPC_CREAT) is 0.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>A message queue identifier is to be created but the system-imposed limit on the maximum number of allowed message queue identifiers system-wide would be exceeded.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>EXAMPLES</h2>
<p>None.</p> <h2>APPLICATION USAGE</h2>
<p>The POSIX Realtime Extension defines alternative interfaces for interprocess communication (IPC). Application developers who need to use IPC should design their applications so that modules using the IPC routines described in <i>Section 2.7</i>, <i>XSI Interprocess Communication</i> can be easily modified to use the alternative interfaces.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 2.7</i>, <i>XSI Interprocess Communication</i>, <i>Section 2.8</i>, <i>Realtime</i>, <i><i>ftok</i>()</i>, <i><i>mq_close</i>()</i>, <i><i>mq_getattr</i>()</i>, <i><i>mq_notify</i>()</i>, <i><i>mq_open</i>()</i>, <i><i>mq_receive</i>()</i>, <i><i>mq_send</i>()</i>, <i><i>mq_setattr</i>()</i>, <i><i>mq_unlink</i>()</i>, <i><i>msgctl</i>()</i>, <i><i>msgrcv</i>()</i>, <i><i>msgsnd</i>()</i></p>
<p>The Base Definitions volume of POSIX.1‐2017, <i>Section 3.226</i>, <i>Message Queue</i>, <i><b>&lt;sys_msg.h&gt;</b></i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
