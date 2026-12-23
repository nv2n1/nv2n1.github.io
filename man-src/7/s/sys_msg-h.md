---
title: "sys_msg.h(7)"
name: "sys_msg-h"
section: "7"
letter: "s"
url: "/docs/linux/man/7-sys_msg-h/"
description: "sys/msg.h – XSI message queue structures"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>sys/msg.h – XSI message queue structures</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;sys/msg.h&gt;</i> header shall define the following data types through <b>typedef</b>:</p>
<dl> 
<dt><b>msgqnum_t</b></dt> 
<dd>Used for the number of messages in the message queue.</dd> 
<dt><b>msglen_t</b></dt> 
<dd>Used for the number of bytes allowed in a message queue.</dd>
</dl>
<p>These types shall be unsigned integer types that are able to store values at least as large as a type <b>unsigned short</b>.</p>
<p>The <i>&lt;sys/msg.h&gt;</i> header shall define the following symbolic constant as a message operation flag:</p>
<dl> 
<dt>MSG_NOERROR</dt> 
<dd>No error if big message.</dd>
</dl>
<p>The <i>&lt;sys/msg.h&gt;</i> header shall define the <b>msqid_ds</b> structure, which shall include the following members:</p>
 <pre>struct ipc_perm msg_perm   Operation permission structure.
msgqnum_t       msg_qnum   Number of messages currently on queue.
msglen_t        msg_qbytes Maximum number of bytes allowed on queue.
pid_t           msg_lspid  Process ID of last <i>msgsnd</i>().
pid_t           msg_lrpid  Process ID of last <i>msgrcv</i>().
time_t          msg_stime  Time of last <i>msgsnd</i>().
time_t          msg_rtime  Time of last <i>msgrcv</i>().
time_t          msg_ctime  Time of last change.</pre> <p>The <i>&lt;sys/msg.h&gt;</i> header shall define the <b>pid_t</b>, <b>size_t</b>, <b>ssize_t</b>, and <b>time_t</b> types as described in <i>&lt;sys/types.h&gt;</i>.</p>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>int       msgctl(int, int, struct msqid_ds *);
int       msgget(key_t, int);
ssize_t   msgrcv(int, void *, size_t, long, int);
int       msgsnd(int, const void *, size_t, int);</pre> <p>In addition, the <i>&lt;sys/msg.h&gt;</i> header shall include the <i>&lt;sys/ipc.h&gt;</i> header.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;sys_ipc.h&gt;</b></i>, <i><b>&lt;sys_types.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>msgctl</i>()</i>, <i><i>msgget</i>()</i>, <i><i>msgrcv</i>()</i>, <i><i>msgsnd</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
