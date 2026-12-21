---

title: "mq_notify(2)"
name: "mq_notify"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_notify/"
description: "mq_notify – register for notification when a message is available"
---

<p>mq_notify – register for notification when a message is available</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
#include &lt;signal.h&gt;           /* Definition of SIGEV_* constants */
int mq_notify(mqd_t mqdes, const struct sigevent *sevp);</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_notify</b>() allows the calling process to register or unregister for delivery of an asynchronous notification when a new message arrives on the empty message queue referred to by the message queue descriptor <i>mqdes</i>.</p>
<p>The <i>sevp</i> argument is a pointer to a <i>sigevent</i> structure. For the definition and general details of this structure, see <b>sigevent</b>(3type).</p>
<p>If <i>sevp</i> is a non-null pointer, then <b>mq_notify</b>() registers the calling process to receive message notification. The <i>sigev_notify</i> field of the <i>sigevent</i> structure to which <i>sevp</i> points specifies how notification is to be performed. This field has one of the following values:</p>
<dl> 
<dt><b>SIGEV_NONE</b></dt> 
<dd>A &quot;null&quot; notification: the calling process is registered as the target for notification, but when a message arrives, no notification is sent.</dd> 
<dt><b>SIGEV_SIGNAL</b></dt> 
<dd>Notify the process by sending the signal specified in <i>sigev_signo</i>. See <b>sigevent</b>(3type) for general details. The <i>si_code</i> field of the <i>siginfo_t</i> structure will be set to <b>SI_MESGQ</b>. In addition, <i>si_pid</i> will be set to the PID of the process that sent the message, and <i>si_uid</i> will be set to the real user ID of the sending process.</dd> 
<dt><b>SIGEV_THREAD</b></dt> 
<dd>Upon message delivery, invoke <i>sigev_notify_function</i> as if it were the start function of a new thread. See <b>sigevent</b>(3type) for details.</dd>
</dl>
<p>Only one process can be registered to receive notification from a message queue.</p>
<p>If <i>sevp</i> is NULL, and the calling process is currently registered to receive notifications for this message queue, then the registration is removed; another process can then register to receive a message notification for this queue.</p>
<p>Message notification occurs only when a new message arrives and the queue was previously empty. If the queue was not empty at the time <b>mq_notify</b>() was called, then a notification will occur only after the queue is emptied and a new message arrives.</p>
<p>If another process or thread is waiting to read a message from an empty queue using <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), then any message notification registration is ignored: the message is delivered to the process or thread calling <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), and the message notification registration remains in effect.</p>
<p>Notification occurs once: after a notification is delivered, the notification registration is removed, and another process can register for message notification. If the notified process wishes to receive the next notification, it can use <b>mq_notify</b>() to request a further notification. This should be done before emptying all unread messages from the queue. (Placing the queue in nonblocking mode is useful for emptying the queue of messages without blocking once it is empty.)</p> <h2>RETURN VALUE</h2>
<p>On success <b>mq_notify</b>() returns 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The message queue descriptor specified in <i>mqdes</i> is invalid.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Another process has already registered to receive notification for this message queue.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>sevp-&gt;sigev_notify</i> is not one of the permitted values; or <i>sevp-&gt;sigev_notify</i> is <b>SIGEV_SIGNAL</b> and <i>sevp-&gt;sigev_signo</i> is not a valid signal number.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory.</dd>
</dl>
<p>POSIX.1-2008 says that an implementation <i>may</i> generate an <b>EINVAL</b> error if <i>sevp</i> is NULL, and the caller is not currently registered to receive notifications for the queue <i>mqdes</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_notify ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>In the glibc implementation, the <b>mq_notify</b>() library function is implemented on top of the system call of the same name. When <i>sevp</i> is NULL, or specifies a notification mechanism other than <b>SIGEV_THREAD</b>, the library function directly invokes the system call. For <b>SIGEV_THREAD</b>, much of the implementation resides within the library, rather than the kernel. (This is necessarily so, since the thread involved in handling the notification is one that must be managed by the C library POSIX threads implementation.) The implementation involves the use of a raw <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7) socket and creates a new thread for each notification that is delivered to the process.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The following program registers a notification request for the message queue named in its command-line argument. Notification is performed by creating a thread. The thread executes a function which reads one message from the queue and then terminates the process.</p> <h3>Program source</h3>
<pre>#include &lt;err.h&gt;
#include &lt;mqueue.h&gt;
#include &lt;pthread.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;unistd.h&gt;
static void                     /* Thread start function */
tfunc(union sigval sv)
{
    struct mq_attr attr;
    ssize_t nr;
    void *buf;
    mqd_t mqdes = *((mqd_t *) sv.sival_ptr);
    /* Determine max. msg size; allocate buffer to receive msg */
    if (mq_getattr(mqdes, &amp;attr) == -1)
        err(EXIT_FAILURE, &quot;mq_getattr&quot;);
    buf = malloc(attr.mq_msgsize);
    if (buf == NULL)
        err(EXIT_FAILURE, &quot;malloc&quot;);
    nr = mq_receive(mqdes, buf, attr.mq_msgsize, NULL);
    if (nr == -1)
        err(EXIT_FAILURE, &quot;mq_receive&quot;);
    printf(&quot;Read %zd bytes from MQ\n&quot;, nr);
    free(buf);
    exit(EXIT_SUCCESS);         /* Terminate the process */
}
int
main(int argc, char *argv[])
{
    mqd_t mqdes;
    struct sigevent sev;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;mq-name&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    mqdes = mq_open(argv[1], O_RDONLY);
    if (mqdes == (mqd_t) -1)
        err(EXIT_FAILURE, &quot;mq_open&quot;);
    sev.sigev_notify = SIGEV_THREAD;
    sev.sigev_notify_function = tfunc;
    sev.sigev_notify_attributes = NULL;
    sev.sigev_value.sival_ptr = &amp;mqdes;   /* Arg. to thread func.  */
    if (mq_notify(mqdes, &amp;sev) == -1)
        err(EXIT_FAILURE, &quot;mq_notify&quot;);
    pause();    /* Process will be terminated by thread function */
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7), <b>sigevent</b>(3type)</p>
