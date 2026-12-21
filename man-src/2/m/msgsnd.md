---

title: "msgsnd(2)"
name: "msgsnd"
section: "2"
letter: "m"
url: "/docs/linux/man/2-msgsnd/"
description: "msgrcv, msgsnd – System V message queue operations"
---

<p>msgrcv, msgsnd – System V message queue operations</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/msg.h&gt;
ssize_t msgrcv(size_t msgsz;
               int msqid, void msgp[msgsz], size_t msgsz, long msgtyp,
               int msgflg);
int msgsnd(size_t msgsz;
               int msqid, const void msgp[msgsz], size_t msgsz,
               int msgflg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>msgsnd</b>() and <b>msgrcv</b>() system calls are used to send messages to, and receive messages from, a System V message queue. The calling process must have write permission on the message queue in order to send a message, and read permission to receive a message.</p>
<p>The <i>msgp</i> argument is a pointer to a caller-defined structure of the following general form:</p>

<pre>struct msgbuf {
    long mtype;       /* message type, must be &gt; 0 */
    char mtext[1];    /* message data */
};
</pre><p>The <i>mtext</i> field is an array (or other structure) whose size is specified by <i>msgsz</i>, a nonnegative integer value. Messages of zero length (i.e., no <i>mtext</i> field) are permitted. The <i>mtype</i> field must have a strictly positive integer value. This value can be used by the receiving process for message selection (see the description of <b>msgrcv</b>() below).</p> <h3>msgsnd()</h3>
<p>The <b>msgsnd</b>() system call appends a copy of the message pointed to by <i>msgp</i> to the message queue whose identifier is specified by <i>msqid</i>.</p>
<p>If sufficient space is available in the queue, <b>msgsnd</b>() succeeds immediately. The queue capacity is governed by the <i>msg_qbytes</i> field in the associated data structure for the message queue. During queue creation this field is initialized to <b>MSGMNB</b> bytes, but this limit can be modified using <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2). A message queue is considered to be full if either of the following conditions is true:</p>
<dl> 
<dt>•</dt> 
<dd>Adding a new message to the queue would cause the total number of bytes in the queue to exceed the queue's maximum size (the <i>msg_qbytes</i> field).</dd> 
<dt>•</dt> 
<dd>Adding another message to the queue would cause the total number of messages in the queue to exceed the queue's maximum size (the <i>msg_qbytes</i> field). This check is necessary to prevent an unlimited number of zero-length messages being placed on the queue. Although such messages contain no data, they nevertheless consume (locked) kernel memory.</dd>
</dl>
<p>If insufficient space is available in the queue, then the default behavior of <b>msgsnd</b>() is to block until space becomes available. If <b>IPC_NOWAIT</b> is specified in <i>msgflg</i>, then the call instead fails with the error <b>EAGAIN</b>.</p>
<p>A blocked <b>msgsnd</b>() call may also fail if:</p>
<dl> 
<dt>•</dt> 
<dd>the queue is removed, in which case the system call fails with <i>errno</i> set to <b>EIDRM</b>; or</dd> 
<dt>•</dt> 
<dd>a signal is caught, in which case the system call fails with <i>errno</i> set to <b>EINTR</b>; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7). (<b>msgsnd</b>() is never automatically restarted after being interrupted by a signal handler, regardless of the setting of the <b>SA_RESTART</b> flag when establishing a signal handler.)</dd>
</dl>
<p>Upon successful completion the message queue data structure is updated as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>msg_lspid</i> is set to the process ID of the calling process.</dd> 
<dt>•</dt> 
<dd><i>msg_qnum</i> is incremented by 1.</dd> 
<dt>•</dt> 
<dd><i>msg_stime</i> is set to the current time.</dd>
</dl> <h3>msgrcv()</h3>
<p>The <b>msgrcv</b>() system call removes a message from the queue specified by <i>msqid</i> and places it in the buffer pointed to by <i>msgp</i>.</p>
<p>The argument <i>msgsz</i> specifies the maximum size in bytes for the member <i>mtext</i> of the structure pointed to by the <i>msgp</i> argument. If the message text has length greater than <i>msgsz</i>, then the behavior depends on whether <b>MSG_NOERROR</b> is specified in <i>msgflg</i>. If <b>MSG_NOERROR</b> is specified, then the message text will be truncated (and the truncated part will be lost); if <b>MSG_NOERROR</b> is not specified, then the message isn't removed from the queue and the system call fails returning -1 with <i>errno</i> set to <b>E2BIG</b>.</p>
<p>Unless <b>MSG_COPY</b> is specified in <i>msgflg</i> (see below), the <i>msgtyp</i> argument specifies the type of message requested, as follows:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>msgtyp</i> is 0, then the first message in the queue is read.</dd> 
<dt>•</dt> 
<dd>If <i>msgtyp</i> is greater than 0, then the first message in the queue of type <i>msgtyp</i> is read, unless <b>MSG_EXCEPT</b> was specified in <i>msgflg</i>, in which case the first message in the queue of type not equal to <i>msgtyp</i> will be read.</dd> 
<dt>•</dt> 
<dd>If <i>msgtyp</i> is less than 0, then the first message in the queue with the lowest type less than or equal to the absolute value of <i>msgtyp</i> will be read.</dd>
</dl>
<p>The <i>msgflg</i> argument is a bit mask constructed by ORing together zero or more of the following flags:</p>
<dl> 
<dt><b>IPC_NOWAIT</b></dt> 
<dd>Return immediately if no message of the requested type is in the queue. The system call fails with <i>errno</i> set to <b>ENOMSG</b>.</dd> 
<dt><b>MSG_COPY</b> (since Linux 3.8)</dt> 
<dd>Nondestructively fetch a copy of the message at the ordinal position in the queue specified by <i>msgtyp</i> (messages are considered to be numbered starting at 0).</dd>
<dd>This flag must be specified in conjunction with <b>IPC_NOWAIT</b>, with the result that, if there is no message available at the given position, the call fails immediately with the error <b>ENOMSG</b>. Because they alter the meaning of <i>msgtyp</i> in orthogonal ways, <b>MSG_COPY</b> and <b>MSG_EXCEPT</b> may not both be specified in <i>msgflg</i>.</dd> 
 
<dd>The <b>MSG_COPY</b> flag was added for the implementation of the kernel checkpoint-restore facility and is available only if the kernel was built with the <b>CONFIG_CHECKPOINT_RESTORE</b> option.</dd></dl>
<dl> 
<dt><b>MSG_EXCEPT</b></dt> 
<dd>Used with <i>msgtyp</i> greater than 0 to read the first message in the queue with message type that differs from <i>msgtyp</i>.</dd> 
<dt><b>MSG_NOERROR</b></dt> 
<dd>To truncate the message text if longer than <i>msgsz</i> bytes.</dd>
</dl>
<p>If no message of the requested type is available and <b>IPC_NOWAIT</b> isn't specified in <i>msgflg</i>, the calling process is blocked until one of the following conditions occurs:</p>
<dl> 
<dt>•</dt> 
<dd>A message of the desired type is placed in the queue.</dd> 
<dt>•</dt> 
<dd>The message queue is removed from the system. In this case, the system call fails with <i>errno</i> set to <b>EIDRM</b>.</dd> 
<dt>•</dt> 
<dd>The calling process catches a signal. In this case, the system call fails with <i>errno</i> set to <b>EINTR</b>. (<b>msgrcv</b>() is never automatically restarted after being interrupted by a signal handler, regardless of the setting of the <b>SA_RESTART</b> flag when establishing a signal handler.)</dd>
</dl>
<p>Upon successful completion the message queue data structure is updated as follows:</p>
<dl> 
 
<dd><i>msg_lrpid</i> is set to the process ID of the calling process.</dd> 
 
<dd><i>msg_qnum</i> is decremented by 1.</dd> 
 
<dd><i>msg_rtime</i> is set to the current time.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>msgsnd</b>() returns 0 and <b>msgrcv</b>() returns the number of bytes actually copied into the <i>mtext</i> array. On failure, both functions return -1, and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>msgsnd</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have write permission on the message queue, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EAGAIN</b></dt> 
<dd>The message can't be sent due to the <i>msg_qbytes</i> limit for the queue and <b>IPC_NOWAIT</b> was specified in <i>msgflg</i>.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address pointed to by <i>msgp</i> isn't accessible.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>The message queue was removed.</dd> 
<dt><b>EINTR</b></dt> 
<dd>Sleeping on a full message queue condition, the process caught a signal.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Invalid <i>msqid</i> value, or nonpositive <i>mtype</i> value, or invalid <i>msgsz</i> value (less than 0 or greater than the system value <b>MSGMAX</b>).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system does not have enough memory to make a copy of the message pointed to by <i>msgp</i>.</dd>
</dl>
<p><b>msgrcv</b>() can fail with the following errors:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>The message text length is greater than <i>msgsz</i> and <b>MSG_NOERROR</b> isn't specified in <i>msgflg</i>.</dd> 
<dt><b>EACCES</b></dt> 
<dd>The calling process does not have read permission on the message queue, and does not have the <b>CAP_IPC_OWNER</b> capability in the user namespace that governs its IPC namespace.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address pointed to by <i>msgp</i> isn't accessible.</dd> 
<dt><b>EIDRM</b></dt> 
<dd>While the process was sleeping to receive a message, the message queue was removed.</dd> 
<dt><b>EINTR</b></dt> 
<dd>While the process was sleeping to receive a message, the process caught a signal; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>msqid</i> was invalid, or <i>msgsz</i> was less than 0.</dd> 
<dt><b>EINVAL</b> (since Linux 3.14)</dt> 
<dd><i>msgflg</i> specified <b>MSG_COPY</b>, but not <b>IPC_NOWAIT</b>.</dd> 
<dt><b>EINVAL</b> (since Linux 3.14)</dt> 
<dd><i>msgflg</i> specified both <b>MSG_COPY</b> and <b>MSG_EXCEPT</b>.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd><b>IPC_NOWAIT</b> was specified in <i>msgflg</i> and no message of the requested type existed on the message queue.</dd> 
<dt><b>ENOMSG</b></dt> 
<dd><b>IPC_NOWAIT</b> and <b>MSG_COPY</b> were specified in <i>msgflg</i> and the queue contains fewer than <i>msgtyp</i> messages.</dd> 
<dt><b>ENOSYS</b> (since Linux 3.8)</dt> 
<dd>Both <b>MSG_COPY</b> and <b>IPC_NOWAIT</b> were specified in <i>msgflg</i>, and this kernel was configured without <b>CONFIG_CHECKPOINT_RESTORE</b>.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024 XSI.</p>
<p>The <b>MSG_EXCEPT</b> and <b>MSG_COPY</b> flags are Linux-specific; their definitions can be obtained by defining the <b>_GNU_SOURCE</b> feature test macro.</p> <h2>HISTORY</h2>
<p>SVr4, SUSv1, POSIX.1-2001 XSI.</p>
<p>The <i>msgp</i> argument is declared as <i>struct msgbuf *</i> in glibc 2.0 and 2.1. It is declared as <i>void *</i> in glibc 2.2 and later, as required by SUSv2 and SUSv3.</p> <h2>NOTES</h2>
<p>The following limits on message queue resources affect the <b>msgsnd</b>() call:</p>
<dl> 
<dt><b>MSGMAX</b></dt> 
<dd>Maximum size of a message text, in bytes (default value: 8192 bytes). On Linux, this limit can be read and modified via <i>/proc/sys/kernel/msgmax</i>.</dd> 
<dt><b>MSGMNB</b></dt> 
<dd>Maximum number of bytes that can be held in a message queue (default value: 16384 bytes). On Linux, this limit can be read and modified via <i>/proc/sys/kernel/msgmnb</i>. A privileged process (Linux: a process with the <b>CAP_SYS_RESOURCE</b> capability) can increase the size of a message queue beyond <b>MSGMNB</b> using the <b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2) <b>IPC_SET</b> operation.</dd>
</dl>
<p>The implementation has no intrinsic system-wide limits on the number of message headers (<b>MSGTQL</b>) and the number of bytes in the message pool (<b>MSGPOOL</b>).</p> <h2>BUGS</h2>
<p>In Linux 3.13 and earlier, if <b>msgrcv</b>() was called with the <b>MSG_COPY</b> flag, but without <b>IPC_NOWAIT</b>, and the message queue contained less than <i>msgtyp</i> messages, then the call would block until the next message is written to the queue. At that point, the call would return a copy of the message, <i>regardless</i> of whether that message was at the ordinal position <i>msgtyp</i>. This bug is fixed in Linux 3.14.</p>
<p>Specifying both <b>MSG_COPY</b> and <b>MSC_EXCEPT</b> in <i>msgflg</i> is a logical error (since these flags impose different interpretations on <i>msgtyp</i>). In Linux 3.13 and earlier, this error was not diagnosed by <b>msgrcv</b>(). This bug is fixed in Linux 3.14.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>msgsnd</b>() and <b>msgrcv</b>().</p>
<p>The example program is first run with the <b>-s</b> option to send a message and then run again with the <b>-r</b> option to receive a message.</p>
<p>The following shell session shows a sample run of the program:</p>

<pre>$<b> ./a.out -s</b>
sent: a message at Wed Mar  4 16:25:45 2015</pre>
<pre>$<b> ./a.out -r</b>
message received: a message at Wed Mar  4 16:25:45 2015
</pre><h3>Program source</h3>

<pre>#include &lt;errno.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/ipc.h&gt;
#include &lt;sys/msg.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
struct msgbuf {
    long mtype;
    char mtext[80];
};
static void
usage(char *prog_name, char *msg)
{
    if (msg != NULL)
        fputs(msg, stderr);
    fprintf(stderr, &quot;Usage: %s [options]\n&quot;, prog_name);
    fprintf(stderr, &quot;Options are:\n&quot;);
    fprintf(stderr, &quot;-s        send message using msgsnd()\n&quot;);
    fprintf(stderr, &quot;-r        read message using msgrcv()\n&quot;);
    fprintf(stderr, &quot;-t        message type (default is 1)\n&quot;);
    fprintf(stderr, &quot;-k        message queue key (default is 1234)\n&quot;);
    exit(EXIT_FAILURE);
}
static void
send_msg(int qid, int msgtype)
{
    time_t         t;
    struct msgbuf  msg;
    msg.mtype = msgtype;
    time(&amp;t);
    snprintf(msg.mtext, sizeof(msg.mtext), &quot;a message at %s&quot;,
             ctime(&amp;t));
    if (msgsnd(qid, &amp;msg, sizeof(msg.mtext),
               IPC_NOWAIT) == -1)
    {
        perror(&quot;msgsnd error&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;sent: %s\n&quot;, msg.mtext);
}
static void
get_msg(int qid, int msgtype)
{
    struct msgbuf msg;
    if (msgrcv(qid, &amp;msg, sizeof(msg.mtext), msgtype,
               MSG_NOERROR | IPC_NOWAIT) == -1) {
        if (errno != ENOMSG) {
            perror(&quot;msgrcv&quot;);
            exit(EXIT_FAILURE);
        }
        printf(&quot;No message available for msgrcv()\n&quot;);
    } else {
        printf(&quot;message received: %s\n&quot;, msg.mtext);
    }
}
int
main(int argc, char *argv[])
{
    int  qid, opt;
    int  mode = 0;               /* 1 = send, 2 = receive */
    int  msgtype = 1;
    int  msgkey = 1234;
    while ((opt = getopt(argc, argv, &quot;srt:k:&quot;)) != -1) {
        switch (opt) {
        case 's':
            mode = 1;
            break;
        case 'r':
            mode = 2;
            break;
        case 't':
            msgtype = atoi(optarg);
            if (msgtype &lt;= 0)
                usage(argv[0], &quot;-t option must be greater than 0\n&quot;);
            break;
        case 'k':
            msgkey = atoi(optarg);
            break;
        default:
            usage(argv[0], &quot;Unrecognized option\n&quot;);
        }
    }
    if (mode == 0)
        usage(argv[0], &quot;must use either -s or -r option\n&quot;);
    qid = msgget(msgkey, IPC_CREAT | 0666);
    if (qid == -1) {
        perror(&quot;msgget&quot;);
        exit(EXIT_FAILURE);
    }
    if (mode == 2)
        get_msg(qid, msgtype);
    else
        send_msg(qid, msgtype);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-msgctl/">msgctl</a></b>(2), <b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p>
