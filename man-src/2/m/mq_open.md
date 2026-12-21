---

title: "mq_open(2)"
name: "mq_open"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_open/"
description: "mq_open – open a message queue"
---

<p>mq_open – open a message queue</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;           /* For O_* constants */
#include &lt;sys/stat.h&gt;        /* For mode constants */
#include &lt;mqueue.h&gt;
mqd_t mq_open(const char *name, int oflag);
mqd_t mq_open(const char *name, int oflag, mode_t mode,
              struct mq_attr *attr);</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_open</b>() creates a new POSIX message queue or opens an existing queue. The queue is identified by <i>name</i>. For details of the construction of <i>name</i>, see <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7).</p>
<p>The <i>oflag</i> argument specifies flags that control the operation of the call. (Definitions of the flags values can be obtained by including <i>&lt;fcntl.h&gt;</i>.) Exactly one of the following must be specified in <i>oflag</i>:</p>
<dl> 
<dt><b>O_RDONLY</b></dt> 
<dd>Open the queue to receive messages only.</dd> 
<dt><b>O_WRONLY</b></dt> 
<dd>Open the queue to send messages only.</dd> 
<dt><b>O_RDWR</b></dt> 
<dd>Open the queue to both send and receive messages.</dd>
</dl>
<p>Zero or more of the following flags can additionally be <i>OR</i>ed in <i>oflag</i>:</p>
<dl> 
<dt><b>O_CLOEXEC</b> (since Linux 2.6.26)</dt> 
<dd>Set the close-on-exec flag for the message queue descriptor. See <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for a discussion of why this flag is useful.</dd> 
<dt><b>O_CREAT</b></dt> 
<dd>Create the message queue if it does not exist. The owner (user ID) of the message queue is set to the effective user ID of the calling process. The group ownership (group ID) is set to the effective group ID of the calling process.</dd> 
<dt><b>O_EXCL</b></dt> 
<dd>If <b>O_CREAT</b> was specified in <i>oflag</i>, and a queue with the given <i>name</i> already exists, then fail with the error <b>EEXIST</b>.</dd> 
<dt><b>O_NONBLOCK</b></dt> 
<dd>Open the queue in nonblocking mode. In circumstances where <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3) and <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3) would normally block, these functions instead fail with the error <b>EAGAIN</b>.</dd>
</dl>
<p>If <b>O_CREAT</b> is specified in <i>oflag</i>, then two additional arguments must be supplied. The <i>mode</i> argument specifies the permissions to be placed on the new queue, as for <b><a href="/docs/linux/man/2-open/">open</a></b>(2). (Symbolic definitions for the permissions bits can be obtained by including <i>&lt;sys/stat.h&gt;</i>.) The permissions settings are masked against the process umask.</p>
<p>The fields of the <i>struct mq_attr</i> pointed to <i>attr</i> specify the maximum number of messages and the maximum size of messages that the queue will allow. This structure is defined as follows:</p>

<pre>struct mq_attr {
    long mq_flags;       /* Flags (ignored for mq_open()) */
    long mq_maxmsg;      /* Max. # of messages on queue */
    long mq_msgsize;     /* Max. message size (bytes) */
    long mq_curmsgs;     /* # of messages currently in queue
                            (ignored for mq_open()) */
};
</pre><p>Only the <i>mq_maxmsg</i> and <i>mq_msgsize</i> fields are employed when calling <b>mq_open</b>(); the values in the remaining fields are ignored.</p>
<p>If <i>attr</i> is NULL, then the queue is created with implementation-defined default attributes. Since Linux 3.5, two <i>/proc</i> files can be used to control these defaults; see <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7) for details.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>mq_open</b>() returns a message queue descriptor for use by other message queue functions. On error, <b>mq_open</b>() returns <i>(mqd_t) -1</i>, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The queue exists, but the caller does not have permission to open it in the specified mode.</dd> 
<dt><b>EACCES</b></dt> 
<dd><i>name</i> contained more than one slash.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>Both <b>O_CREAT</b> and <b>O_EXCL</b> were specified in <i>oflag</i>, but a queue with this <i>name</i> already exists.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>name</i> doesn't follow the format in <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>O_CREAT</b> was specified in <i>oflag</i>, and <i>attr</i> was not NULL, but <i>attr-&gt;mq_maxmsg</i> or <i>attr-&gt;mq_msqsize</i> was invalid. Both of these fields must be greater than zero. In a process that is unprivileged (does not have the <b>CAP_SYS_RESOURCE</b> capability), <i>attr-&gt;mq_maxmsg</i> must be less than or equal to the <i>msg_max</i> limit, and <i>attr-&gt;mq_msgsize</i> must be less than or equal to the <i>msgsize_max</i> limit. In addition, even in a privileged process, <i>attr-&gt;mq_maxmsg</i> cannot exceed the <b>HARD_MAX</b> limit. (See <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7) for details of these limits.)</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file and message queue descriptors has been reached (see the description of <b>RLIMIT_NOFILE</b> in <b><a href="/docs/linux/man/2-getrlimit/">getrlimit</a></b>(2)).</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>name</i> was too long.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files and message queues has been reached.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The <b>O_CREAT</b> flag was not specified in <i>oflag</i>, and no queue with this <i>name</i> exists.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>name</i> was just &quot;/&quot; followed by no other characters.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory.</dd> 
<dt><b>ENOSPC</b></dt> 
<dd>Insufficient space for the creation of a new message queue. This probably occurred because the <i>queues_max</i> limit was encountered; see <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7).</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_open ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>The <b>mq_open</b>() library function is implemented on top of a system call of the same name. The library function performs the check that the <i>name</i> starts with a slash (/), giving the <b>EINVAL</b> error if it does not. The kernel system call expects <i>name</i> to contain no preceding slash, so the C library function passes <i>name</i> without the preceding slash (i.e., <i>name+1</i>) to the system call.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p>Before Linux 2.6.14, the process umask was not applied to the permissions specified in <i>mode</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)</p>
