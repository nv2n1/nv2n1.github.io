---
title: "mq_setattr(3)"
name: "mq_setattr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mq_setattr/"
description: "mq_getattr, mq_setattr – get/set message queue attributes"
---

<p>mq_getattr, mq_setattr – get/set message queue attributes</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int mq_getattr(mqd_t mqdes, struct mq_attr *attr);
int mq_setattr(mqd_t mqdes, const struct mq_attr *restrict newattr,
               struct mq_attr *restrict oldattr);</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_getattr</b>() and <b>mq_setattr</b>() respectively retrieve and modify attributes of the message queue referred to by the message queue descriptor <i>mqdes</i>.</p>
<p><b>mq_getattr</b>() returns an <i>mq_attr</i> structure in the buffer pointed by <i>attr</i>. This structure is defined as:</p>

<pre>struct mq_attr {
    long mq_flags;       /* Flags: 0 or O_NONBLOCK */
    long mq_maxmsg;      /* Max. # of messages on queue */
    long mq_msgsize;     /* Max. message size (bytes) */
    long mq_curmsgs;     /* # of messages currently in queue */
};
</pre><p>The <i>mq_flags</i> field contains flags associated with the open message queue description. This field is initialized when the queue is created by <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3). The only flag that can appear in this field is <b>O_NONBLOCK</b>.</p>
<p>The <i>mq_maxmsg</i> and <i>mq_msgsize</i> fields are set when the message queue is created by <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3). The <i>mq_maxmsg</i> field is an upper limit on the number of messages that may be placed on the queue using <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3). The <i>mq_msgsize</i> field is an upper limit on the size of messages that may be placed on the queue. Both of these fields must have a value greater than zero. Two <i>/proc</i> files that place ceilings on the values for these fields are described in <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7).</p>
<p>The <i>mq_curmsgs</i> field returns the number of messages currently held in the queue.</p>
<p><b>mq_setattr</b>() sets message queue attributes using information supplied in the <i>mq_attr</i> structure pointed to by <i>newattr</i>. The only attribute that can be modified is the setting of the <b>O_NONBLOCK</b> flag in <i>mq_flags</i>. The other fields in <i>newattr</i> are ignored. If the <i>oldattr</i> field is not NULL, then the buffer that it points to is used to return an <i>mq_attr</i> structure that contains the same information that is returned by <b>mq_getattr</b>().</p> <h2>RETURN VALUE</h2>
<p>On success <b>mq_getattr</b>() and <b>mq_setattr</b>() return 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The message queue descriptor specified in <i>mqdes</i> is invalid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>newattr-&gt;mq_flags</i> contained set bits other than <b>O_NONBLOCK</b>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_getattr (), mq_setattr ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On Linux, <b>mq_getattr</b>() and <b>mq_setattr</b>() are library functions layered on top of the <b><a href="/docs/linux/man/2-mq_getsetattr/">mq_getsetattr</a></b>(2) system call.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The program below can be used to show the default <i>mq_maxmsg</i> and <i>mq_msgsize</i> values that are assigned to a message queue that is created with a call to <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3) in which the <i>attr</i> argument is NULL. Here is an example run of the program:</p>

<pre>$<b> ./a.out /testq</b>;
Maximum # of messages on queue:   10
Maximum message size:             8192
</pre><p>Since Linux 3.5, the following <i>/proc</i> files (described in <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)) can be used to control the defaults:</p>

<pre>$<b> uname -sr</b>;
Linux 3.8.0
$<b> cat /proc/sys/fs/mqueue/msg_default</b>;
10
$<b> cat /proc/sys/fs/mqueue/msgsize_default</b>;
8192
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;mqueue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    mqd_t mqd;
    struct mq_attr attr;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s mq-name\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    mqd = mq_open(argv[1], O_CREAT | O_EXCL, 0600, NULL);
    if (mqd == (mqd_t) -1)
        err(EXIT_FAILURE, &quot;mq_open&quot;);
    if (mq_getattr(mqd, &amp;attr) == -1)
        err(EXIT_FAILURE, &quot;mq_getattr&quot;);
    printf(&quot;Maximum # of messages on queue:   %ld\n&quot;, attr.mq_maxmsg);
    printf(&quot;Maximum message size:             %ld\n&quot;, attr.mq_msgsize);
    if (mq_unlink(argv[1]) == -1)
        err(EXIT_FAILURE, &quot;mq_unlink&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)</p>
