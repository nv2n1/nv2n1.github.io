---

title: "mq_getsetattr(2)"
name: "mq_getsetattr"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_getsetattr/"
description: "mq_getsetattr – get/set message queue attributes"
---

<p>mq_getsetattr – get/set message queue attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;           /* Definition of struct mq_attr */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_mq_getsetattr, mqd_t mqdes,
            const struct mq_attr *newattr, struct mq_attr *oldattr);</code></pre><h2>DESCRIPTION</h2>
<p>Do not use this system call.</p>
<p>This is the low-level system call used to implement <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3) and <b><a href="/docs/linux/man/3-mq_setattr/">mq_setattr</a></b>(3). For an explanation of how this system call operates, see the description of <b><a href="/docs/linux/man/3-mq_setattr/">mq_setattr</a></b>(3).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>NOTES</h2>
<p>Never call it unless you are writing a C library!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)</p>
