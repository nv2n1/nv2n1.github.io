---

title: "msgctl(2)"
name: "msgctl"
section: "2"
letter: "m"
url: "/docs/linux/man/2-msgctl/"
description: "msgctl – System V message control operations"
---

<p>msgctl – System V message control operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
int msgctl(int msqid, int op, struct msqid_ds *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>msgctl</b>() performs the control operation specified by <i>op</i> on the System V message queue with identifier <i>msqid</i>.</p>
<p>The <i>msqid_ds</i> data structure is defined in <i>&lt;sys/msg.h&gt;</i> as follows:</p>

<pre>struct msqid_ds {
    struct ipc_perm msg_perm;   /* Ownership and permissions */
    time_t          msg_stime;  /* Time of last msgsnd(2) */
    time_t          msg_rtime;  /* Time of last msgrcv(2) */
    time_t          msg_ctime;  /* Time of creation or last
                                   modification by msgctl() */
    unsigned long   msg_cbytes; /* # of bytes in queue */
    msgqnum_t       msg_qnum;   /* # number of messages in queue */
    msglen_t        msg_qbytes; /* Maximum # of bytes in queue */
    pid_t           msg_lspid;  /* PID of last msgsnd(2) */
    pid_t           msg_lrpid;  /* PID of last msgrcv(2) */
};
</pre><p>The fields of the <i>msqid_ds</i> structure are as follows:</p>
<dl> 
<dt><i>msg_perm</i></dt> 
<dd>This is an <i>ipc_perm</i> structure (see below) that specifies the access permissions on the message queue.</dd> 
<dt><i>msg_stime</i></dt> 
<dd>Time of the last <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2) system call.</dd> 
<dt><i>msg_rtime</i></dt> 
<dd>Time of the last <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2) system call.</dd> 
<dt><i>msg_ctime</i></dt> 
<dd>Time of creation of queue or time of last <b>msgctl</b>() <b>IPC_SET</b> operation.</dd> 
<dt><i>msg_cbytes</i></dt> 
<dd>Number of bytes in all messages currently on the message queue. This is a nonstandard Linux extension that is not specified in POSIX.</dd> 
<dt><i>msg_qnum</i></dt> 
<dd>Number of messages currently on the message queue.</dd> 
<dt><i>msg_qbytes</i></dt> 
<dd>Maximum number of bytes of message text allowed on the message queue.</dd> 
<dt><i>msg_lspid</i></dt> 
<dd>ID of the process that performed the last <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2) system call.</dd> 
<dt><i>msg_lrpid</i></dt> 
<dd>ID of the process that performed the last <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2) system call.</dd>
</dl>
<p>The <i>ipc_perm</i> structure is defined as follows (the highlighted fields are settable using <b>IPC_SET</b>):</p>

<pre>struct ipc_perm {
    key_t          __key;       /* Key supplied to msgget(2) */
    uid_t          <b>uid</b>;         /* Effective UID of owner */
    gid_t          <b>gid</b>;         /* Effective GID of owner */
    uid_t          cuid;        /* Effective UID of creator */
    gid_t          cgid;        /* Effective GID of creator */
    unsigned short <b>mode</b>;        /* Permissions */
    unsigned short __seq;       /* Sequence number */
};
</pre><p>The least significant 9 bits of the <i>mode</i> field of the <i>ipc_perm</i> structure define the access permissions for the message queue. The permission bits are as follows:</p>
<table> <tr> <td>0400</td> <td>Read by user</td> </tr> <tr> <td>0200</td> <td>Write by user</td> </tr> <tr> <td>0040</td> <td>Read by group</td> </tr> <tr> <td>0020</td> <td>Write by group</td> </tr> <tr> <td>0004</td> <td>Read by others</td> </tr> <tr> <td>0002</td> <td>Write by others</td> </tr>
</table>
<p>Bits 0100, 0010, and 0001 (the execute bits) are unused by the system.</p>
<p>Valid values for <i>op</i> are:</p>
<dl> 
<dt><b>IPC_STAT</b></dt> 
<dd>Copy information from the kernel data structure associated with <i>msqid</i> into the <i>msqid_ds</i> structure pointed to by <i>buf</i>. The caller must have read permission on the message queue.</dd> 
<dt><b>IPC_SET</b></dt> 
<dd>Write the values of some members of the <i>msqid_ds</i> structure pointed to by <i>buf</i> to the kernel data structure associated with this message queue, updating also its <i>msg_ctime</i> member.</dd>
<dd>The following members of the structure are updated: <i>msg_qbytes</i>, <i>msg_perm.uid</i>, <i>msg_perm.gid</i>, and (the least significant 9 bits of) <i>msg_perm.mode</i>.</dd> 
 
<dd>The effective UID of the calling process must match the owner (<i>msg_perm.uid</i>) or creator (<i>msg_perm.cuid</i>) of the message queue, or the caller must be privileged. Appropriate privilege (Linux: the <b>CAP_SYS_RESOURCE</b> capability) is required to raise the <i>msg_qbytes</i> value beyond the system parameter <b>MSGMNB</b>.</dd></dl>
<dl> 
<dt><b>IPC_RMID</b></dt> 
<dd>Immediately remove the message queue, awakening all waiting reader and writer processes (with an error return and <i>errno</i> set to <b>EIDRM</b>). The calling process must have appropriate privileges or its effective user ID must be either that of the creator or owner of the message queue. The third argument to <b>msgctl</b>() is ignored in this case.</dd> 
<dt><b>IPC_INFO</b> (Linux-specific)</dt> 
<dd>Return information about system-wide message queue limits and parameters in the structure pointed to by <i>buf</i>. This structure is of type <i>msginfo</i> (thus, a cast is required), defined in <i>&lt;sys/msg.h&gt;</i> if the <b>_GNU_SOURCE</b> feature test macro is defined:</dd>
<dd><pre>struct msginfo {
    int msgpool; /* Size in kibibytes of buffer pool
                    used to hold message data;
                    unused within kernel */
    int msgmap;  /* Maximum number of entries in message
                    map; unused within kernel */
    int msgmax;  /* Maximum number of bytes that can be
                    written in a single message */
    int msgmnb;  /* Maximum number of bytes that can be
                    written to queue; used to initialize
                    msg_qbytes during queue creation
                    (msgget(2)) */
    int msgmni;  /* Maximum number of message queues */
    int msgssz;  /* Message segment size;
                    unused within kernel */
    int msgtql;  /* Maximum number of messages on all queues
                    in system; unused within kernel */
    unsigned short msgseg;
                 /* Maximum number of segments;
                    unused within kernel */
};
    </pre> </dd> 
 
<dd>The <i>msgmni</i>, <i>msgmax</i>, and <i>msgmnb</i> settings can be changed via <i>/proc</i> files of the same name; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for details.</dd></dl>
<dl> 
<dt><b>MSG_INFO</b> (Linux-specific)</dt> 
<dd>Return a <i>msginfo</i> structure containing the same information as for <b>IPC_INFO</b>, except that the following fields are returned with information about system resources consumed by message queues: the <i>msgpool</i> field returns the number of message queues that currently exist on the system; the <i>msgmap</i> field returns the total number of messages in all queues on the system; and the <i>msgtql</i> field returns the total number of bytes in all messages in all queues on the system.</dd> 
<dt><b>MSG_STAT</b> (Linux-specific)</dt> 
<dd>Return a <i>msqid_ds</i> structure as for <b>IPC_STAT</b>. However, the <i>msqid</i> argument is not a queue identifier, but instead an index into the kernel's internal array that maintains information about all message queues on the system.</dd> 
<dt><b>MSG_STAT_ANY</b> (Linux-specific, since Linux 4.17)</dt> 
<dd>Return a <i>msqid_ds</i> structure as for <b>MSG_STAT</b>. However, <i>msg_perm.mode</i> is not checked for read access for <i>msqid</i> meaning that any user can employ this operation (just as any user may read <i>/proc/sysvipc/msg</i> to obtain the same information).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>IPC_STAT</b>, <b>IPC_SET</b>, and <b>IPC_RMID</b> return 0. A successful <b>IPC_INFO</b> or <b>MSG_INFO</b> operation returns the index of the highest used entry in the kernel's internal array recording information about all message queues. (This information can be used with repeated <b>MSG_STAT</b> or <b>MSG_STAT_ANY</b> operations to obtain information about all queues on the system.) A successful <b>MSG_STAT</b> or <b>MSG_STAT_ANY</b> operation returns the identifier of the queue whose index was given in <i>msqid</i>.</p>
<p>On failure, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The argument <i>op</i> is equal to <b>IPC_STAT</b> or <b>MSG_STAT</b>, but the calling process does not have read permission on the message queue <i>msqid</i>, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The argument <i>op</i> has the value <b>IPC_SET</b> or <b>IPC_STAT</b>, but the address pointed to by <i>buf</i> isn't accessible.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The message queue was removed.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid value for <i>op</i> or <i>msqid</i>. Or: for a <b>MSG_STAT</b> operation, the index value specified in <i>msqid</i> referred to an array slot that is currently unused.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The argument <i>op</i> has the value <b>IPC_SET</b> or <b>IPC_RMID</b>, but the effective user ID of the calling process is not the creator (as found in <i>msg_perm.cuid</i>) or the owner (as found in <i>msg_perm.uid</i>) of the message queue, and the caller is not privileged (Linux: does not have the <b>CAP_SYS_ADMIN</b> capability).</dd> 
<dt><b>EPERM</b></dt> 
<dd>An attempt (<b>IPC_SET</b>) was made to increase <i>msg_qbytes</i> beyond the system parameter <b>MSGMNB</b>, but the caller is not privileged (Linux: does not have the <b>CAP_SYS_RESOURCE</b> capability).</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024 XSI.</p> <h2>HISTORY</h2>
<p>SVr4, SUSv1, POSIX.1-2001 XSI.</p>
<p>Various fields in the <i>struct msqid_ds</i> were typed as <i>short</i> under Linux 2.2 and have become <i>long</i> under Linux 2.4. To take advantage of this, a recompilation under glibc-2.1.91 or later should suffice. (The kernel distinguishes old and new calls by an <b>IPC_64</b> flag in <i>op</i>.)</p> <h2>NOTES</h2>
<p>The <b>IPC_INFO</b>, <b>MSG_STAT</b>, and <b>MSG_INFO</b> operations are used by the <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1) program to provide information on allocated resources. In the future these may modified or moved to a <i>/proc</i> filesystem interface.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
