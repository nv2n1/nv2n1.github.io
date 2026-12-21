---
title: "mq_overview(7)"
name: "mq_overview"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mq_overview/"
description: "mq_overview – overview of POSIX message queues"
---

<p>mq_overview – overview of POSIX message queues</p> <h2>DESCRIPTION</h2>
<p>POSIX message queues allow processes to exchange data in the form of messages. This API is distinct from that provided by System V message queues (<b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), etc.), but provides similar functionality.</p>
<p>Message queues are created and opened using <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3); this function returns a <i>message queue descriptor</i> (<i>mqd_t</i>), which is used to refer to the open message queue in later calls. Each message queue is identified by a name of the form <i>/somename</i>; that is, a null-terminated string of up to <b>NAME_MAX</b> (i.e., 255) characters consisting of an initial slash, followed by one or more characters, none of which are slashes. Two processes can operate on the same queue by passing the same name to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3).</p>
<p>Messages are transferred to and from a queue using <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3) and <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3). When a process has finished using the queue, it closes it using <b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), and when the queue is no longer required, it can be deleted using <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3). Queue attributes can be retrieved and (in some cases) modified using <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3) and <b><a href="/docs/linux/man/3-mq_setattr/">mq_setattr</a></b>(3). A process can request asynchronous notification of the arrival of a message on a previously empty queue using <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3).</p>
<p>A message queue descriptor is a reference to an <i>open message queue description</i> (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)). After a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), a child inherits copies of its parent's message queue descriptors, and these descriptors refer to the same open message queue descriptions as the corresponding message queue descriptors in the parent. Corresponding message queue descriptors in the two processes share the flags (<i>mq_flags</i>) that are associated with the open message queue description.</p>
<p>Each message has an associated <i>priority</i>, and messages are always delivered to the receiving process highest priority first. Message priorities range from 0 (low) to <i>sysconf(_SC_MQ_PRIO_MAX) - 1</i> (high). On Linux, <i>sysconf(_SC_MQ_PRIO_MAX)</i> returns 32768, but POSIX.1 requires only that an implementation support at least priorities in the range 0 to 31; some implementations provide only this range.</p>
<p>The remainder of this section describes some specific details of the Linux implementation of POSIX message queues.</p> <h3>Library interfaces and system calls</h3>
<p>In most cases the <b>mq_*</b>() library interfaces listed above are implemented on top of underlying system calls of the same name. Deviations from this scheme are indicated in the following table:</p> <table> <tr> <td><b>Library interface</b></td> <td><b>System call</b></td> </tr> <tr> <td>mq_close(3)</td> <td>close(2)</td> </tr> <tr> <td>mq_getattr(3)</td> <td>mq_getsetattr(2)</td> </tr> <tr> <td>mq_notify(3)</td> <td>mq_notify(2)</td> </tr> <tr> <td>mq_open(3)</td> <td>mq_open(2)</td> </tr> <tr> <td>mq_receive(3)</td> <td>mq_timedreceive(2)</td> </tr> <tr> <td>mq_send(3)</td> <td>mq_timedsend(2)</td> </tr> <tr> <td>mq_setattr(3)</td> <td>mq_getsetattr(2)</td> </tr> <tr> <td>mq_timedreceive(3)</td> <td>mq_timedreceive(2)</td> </tr> <tr> <td>mq_timedsend(3)</td> <td>mq_timedsend(2)</td> </tr> <tr> <td>mq_unlink(3)</td> <td>mq_unlink(2)</td> </tr>
</table> <h3>Versions</h3>
<p>POSIX message queues have been supported since Linux 2.6.6. glibc support has been provided since glibc 2.3.4.</p> <h3>Kernel configuration</h3>
<p>Support for POSIX message queues is configurable via the <b>CONFIG_POSIX_MQUEUE</b> kernel configuration option. This option is enabled by default.</p> <h3>Persistence</h3>
<p>POSIX message queues have kernel persistence: if not removed by <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), a message queue will exist until the system is shut down.</p> <h3>Linking</h3>
<p>Programs using the POSIX message queue API must be compiled with <i>cc -lrt</i> to link against the real-time library, <i>librt</i>.</p> <h3>/proc interfaces</h3>
<p>The following interfaces can be used to limit the amount of kernel memory consumed by POSIX message queues and to set the default attributes for new message queues:</p>
<dl> 
<dt><i>/proc/sys/fs/mqueue/msg_default</i> (since Linux 3.5)</dt> 
<dd>This file defines the value used for a new queue's <i>mq_maxmsg</i> setting when the queue is created with a call to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3) where <i>attr</i> is specified as NULL. The default value for this file is 10. The minimum and maximum are as for <i>/proc/sys/fs/mqueue/msg_max</i>. A new queue's default <i>mq_maxmsg</i> value will be the smaller of <i>msg_default</i> and <i>msg_max</i>. Before Linux 2.6.28, the default <i>mq_maxmsg</i> was 10; from Linux 2.6.28 to Linux 3.4, the default was the value defined for the <i>msg_max</i> limit.</dd> 
<dt><i>/proc/sys/fs/mqueue/msg_max</i></dt> 
<dd>This file can be used to view and change the ceiling value for the maximum number of messages in a queue. This value acts as a ceiling on the <i>attr-&gt;mq_maxmsg</i> argument given to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3). The default value for <i>msg_max</i> is 10. The minimum value is 1 (10 before Linux 2.6.28). The upper limit is <b>HARD_MSGMAX</b>. The <i>msg_max</i> limit is ignored for privileged processes (<b>CAP_SYS_RESOURCE</b>), but the <b>HARD_MSGMAX</b> ceiling is nevertheless imposed.</dd>
<dd>The definition of <b>HARD_MSGMAX</b> has changed across kernel versions:</dd></dl> <dl> 
<dt>•</dt> 
<dd>Up to Linux 2.6.32: <i>131072 / sizeof(void *)</i></dd> 
<dt>•</dt> 
<dd>Linux 2.6.33 to Linux 3.4: <i>(32768 * sizeof(void *) / 4)</i></dd> 
<dt>•</dt> 
<dd>Since Linux 3.5: 65,536</dd>
</dl> <dl> 
<dt><i>/proc/sys/fs/mqueue/msgsize_default</i> (since Linux 3.5)</dt> 
<dd>This file defines the value used for a new queue's <i>mq_msgsize</i> setting when the queue is created with a call to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3) where <i>attr</i> is specified as NULL. The default value for this file is 8192 (bytes). The minimum and maximum are as for <i>/proc/sys/fs/mqueue/msgsize_max</i>. If <i>msgsize_default</i> exceeds <i>msgsize_max</i>, a new queue's default <i>mq_msgsize</i> value is capped to the <i>msgsize_max</i> limit. Before Linux 2.6.28, the default <i>mq_msgsize</i> was 8192; from Linux 2.6.28 to Linux 3.4, the default was the value defined for the <i>msgsize_max</i> limit.</dd> 
<dt><i>/proc/sys/fs/mqueue/msgsize_max</i></dt> 
<dd>This file can be used to view and change the ceiling on the maximum message size. This value acts as a ceiling on the <i>attr-&gt;mq_msgsize</i> argument given to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3). The default value for <i>msgsize_max</i> is 8192 bytes. The minimum value is 128 (8192 before Linux 2.6.28). The upper limit for <i>msgsize_max</i> has varied across kernel versions:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Before Linux 2.6.28, the upper limit is <b>INT_MAX</b>.</dd> 
<dt>•</dt> 
<dd>From Linux 2.6.28 to Linux 3.4, the limit is 1,048,576.</dd> 
<dt>•</dt> 
<dd>Since Linux 3.5, the limit is 16,777,216 (<b>HARD_MSGSIZEMAX</b>).</dd>
<dd>The <i>msgsize_max</i> limit is ignored for privileged process (<b>CAP_SYS_RESOURCE</b>), but, since Linux 3.5, the <b>HARD_MSGSIZEMAX</b> ceiling is enforced for privileged processes.</dd></dl>
<dl> 
<dt><i>/proc/sys/fs/mqueue/queues_max</i></dt> 
<dd>This file can be used to view and change the system-wide limit on the number of message queues that can be created. The default value for <i>queues_max</i> is 256. No ceiling is imposed on the <i>queues_max</i> limit; privileged processes (<b>CAP_SYS_RESOURCE</b>) can exceed the limit (but see BUGS).</dd>
</dl> <h3>Resource limit</h3>
<p>The <b>RLIMIT_MSGQUEUE</b> resource limit, which places a limit on the amount of space that can be consumed by all of the message queues belonging to a process's real user ID, is described in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2).</p> <h3>Mounting the message queue filesystem</h3>
<p>On Linux, message queues are created in a virtual filesystem. (Other implementations may also provide such a feature, but the details are likely to differ.) This filesystem can be mounted (by the superuser) using the following commands:</p>

<pre>#<b> mkdir /dev/mqueue</b>
#<b> mount -t mqueue none /dev/mqueue</b>
</pre><p>The sticky bit is automatically enabled on the mount directory.</p>
<p>After the filesystem has been mounted, the message queues on the system can be viewed and manipulated using the commands usually used for files (e.g., <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) and <b><a href="/docs/linux/man/1-rm/">rm</a></b>(1)).</p>
<p>The contents of each file in the directory consist of a single line containing information about the queue:</p>

<pre>$<b> cat /dev/mqueue/mymq</b>
QSIZE:129     NOTIFY:2    SIGNO:0    NOTIFY_PID:8260
</pre><p>These fields are as follows:</p>
<dl> 
<dt><b>QSIZE</b></dt> 
<dd>Number of bytes of data in all messages in the queue (but see BUGS).</dd> 
<dt><b>NOTIFY_PID</b></dt> 
<dd>If this is nonzero, then the process with this PID has used <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3) to register for asynchronous message notification, and the remaining fields describe how notification occurs.</dd> 
<dt><b>NOTIFY</b></dt> 
<dd>Notification method: 0 is <b>SIGEV_SIGNAL</b>; 1 is <b>SIGEV_NONE</b>; and 2 is <b>SIGEV_THREAD</b>.</dd> 
<dt><b>SIGNO</b></dt> 
<dd>Signal number to be used for <b>SIGEV_SIGNAL</b>.</dd>
</dl> <h3>Linux implementation of message queue descriptors</h3>
<p>On Linux, a message queue descriptor is actually a file descriptor. (POSIX does not require such an implementation.) This means that a message queue descriptor can be monitored using <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), or <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). This is not portable.</p>
<p>The close-on-exec flag (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) is automatically set on the file descriptor returned by <b><a href="/docs/linux/man/2-mq_open/">mq_open</a></b>(2).</p> <h3>IPC namespaces</h3>
<p>For a discussion of the interaction of POSIX message queue objects and IPC namespaces, see <b><a href="/docs/linux/man/7-ipc_namespaces/">ipc_namespaces</a></b>(7).</p> <h2>NOTES</h2>
<p>System V message queues (<b><a href="/docs/linux/man/2-msgget/">msgget</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), etc.) are an older API for exchanging messages between processes. POSIX message queues provide a better designed interface than System V message queues; on the other hand POSIX message queues are less widely available (especially on older systems) than System V message queues.</p>
<p>Linux does not currently (Linux 2.6.26) support the use of access control lists (ACLs) for POSIX message queues.</p> <h2>BUGS</h2>
<p>Since Linux 3.5 to Linux 3.14, the kernel imposed a ceiling of 1024 (<b>HARD_QUEUESMAX</b>) on the value to which the <i>queues_max</i> limit could be raised, and the ceiling was enforced even for privileged processes. This ceiling value was removed in Linux 3.14, and patches to stable Linux 3.5.x to Linux 3.13.x also removed the ceiling.</p>
<p>As originally implemented (and documented), the QSIZE field displayed the total number of (user-supplied) bytes in all messages in the message queue. Some changes in Linux 3.5 inadvertently changed the behavior, so that this field also included a count of kernel overhead bytes used to store the messages in the queue. This behavioral regression was rectified in Linux 4.2 (and earlier stable kernel series), so that the count once more included just the bytes of user data in messages in the queue.</p> <h2>EXAMPLES</h2>
<p>An example of the use of various message queue functions is shown in <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2), <b><a href="/docs/linux/man/2-mq_getsetattr/">mq_getsetattr</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/7-namespaces/">namespaces</a></b>(7)</p>
