---
title: "mq_close(3)"
name: "mq_close"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mq_close/"
description: "mq_close – close a message queue descriptor"
---

<p>mq_close – close a message queue descriptor</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int mq_close(mqd_t mqdes);</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_close</b>() closes the message queue descriptor <i>mqdes</i>.</p>
<p>If the calling process has attached a notification request (see <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3)) to this message queue via <i>mqdes</i>, then this request is removed, and another process can now attach a notification request.</p> <h2>RETURN VALUE</h2>
<p>On success <b>mq_close</b>() returns 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The message queue descriptor specified in <i>mqdes</i> is invalid.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_close ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>NOTES</h2>
<p>All open message queues are automatically closed on process termination, or upon <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/3-mq_unlink/">mq_unlink</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)</p>
