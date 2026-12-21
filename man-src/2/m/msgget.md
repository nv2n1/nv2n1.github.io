---

title: "msgget(2)"
name: "msgget"
section: "2"
letter: "m"
url: "/docs/linux/man/2-msgget/"
description: "msgget – get a System V message queue identifier"
---

<p>msgget – get a System V message queue identifier</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
int msgget(key_t key, int msgflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>msgget</b>() system call returns the System V message queue identifier associated with the value of the <i>key</i> argument. It may be used either to obtain the identifier of a previously created message queue (when <i>msgflg</i> is zero and <i>key</i> does not have the value <b>IPC_PRIVATE</b>), or to create a new set.</p>
<p>A new message queue is created if <i>key</i> has the value <b>IPC_PRIVATE</b> or <i>key</i> isn't <b>IPC_PRIVATE</b>, no message queue with the given key <i>key</i> exists, and <b>IPC_CREAT</b> is specified in <i>msgflg</i>.</p>
<p>If <i>msgflg</i> specifies both <b>IPC_CREAT</b> and <b>IPC_EXCL</b> and a message queue already exists for <i>key</i>, then <b>msgget</b>() fails with <i>errno</i> set to <b>EEXIST</b>. (This is analogous to the effect of the combination <b>O_CREAT | O_EXCL</b> for <b><a href="/docs/linux/man/2-open/">open</a></b>(2).)</p>
<p>Upon creation, the least significant bits of the argument <i>msgflg</i> define the permissions of the message queue. These permission bits have the same format and semantics as the permissions specified for the <i>mode</i> argument of <b><a href="/docs/linux/man/2-open/">open</a></b>(2). (The execute permissions are not used.)</p>
<p>If a new message queue is created, then its associated data structure <i>msqid_ds</i> (see <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2)) is initialized as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>msg_perm.cuid</i> and <i>msg_perm.uid</i> are set to the effective user ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>msg_perm.cgid</i> and <i>msg_perm.gid</i> are set to the effective group ID of the calling process.</dd> 
<dt>•</dt> 
<dd>The least significant 9 bits of <i>msg_perm.mode</i> are set to the least significant 9 bits of <i>msgflg</i>.</dd> 
<dt>•</dt> 
<dd><i>msg_qnum</i>, <i>msg_lspid</i>, <i>msg_lrpid</i>, <i>msg_stime</i>, and <i>msg_rtime</i> are set to 0.</dd> 
<dt>•</dt> 
<dd><i>msg_ctime</i> is set to the current time.</dd> 
<dt>•</dt> 
<dd><i>msg_qbytes</i> is set to the system limit <b>MSGMNB</b>.</dd>
</dl>
<p>If the message queue already exists the permissions are verified, and a check is made to see if it is marked for destruction.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>msgget</b>() returns the message queue identifier (a nonnegative integer). On failure, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A message queue exists for <i>key</i>, but the calling process does not have permission to access the queue, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><b>IPC_CREAT</b> and <b>IPC_EXCL</b> were specified in <i>msgflg</i>, but a message queue already exists for <i>key</i>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No message queue exists for <i>key</i> and <i>msgflg</i> did not specify <b>IPC_CREAT</b>.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>A message queue has to be created but the system does not have enough memory for the new data structure.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>A message queue has to be created but the system limit for the maximum number of message queues (<b>MSGMNI</b>) would be exceeded.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024 XSI.</p> <h2>HISTORY</h2>
<p>SVr4, SUSv1, POSIX.1-2001 XSI.</p> <h3>Linux</h3>
<p>Until Linux 2.3.20, Linux would return <b>EIDRM</b> for a <b>msgget</b>() on a message queue scheduled for deletion.</p> <h2>NOTES</h2>
<p><b>IPC_PRIVATE</b> isn't a flag field but a <i>key_t</i> type. If this special value is used for <i>key</i>, the system call ignores everything but the least significant 9 bits of <i>msgflg</i> and creates a new message queue (on success).</p>
<p>The following is a system limit on message queue resources affecting a <b>msgget</b>() call:</p>
<dl> 
<dt><b>MSGMNI</b></dt> 
<dd>System-wide limit on the number of message queues. Before Linux 3.19, the default value for this limit was calculated using a formula based on available system memory. Since Linux 3.19, the default value is 32,000. On Linux, this limit can be read and modified via <i>/proc/sys/kernel/msgmni</i>.</dd>
</dl> <h2>BUGS</h2>
<p>The name choice <b>IPC_PRIVATE</b> was perhaps unfortunate, <b>IPC_NEW</b> would more clearly show its function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/3-ftok/">ftok</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
