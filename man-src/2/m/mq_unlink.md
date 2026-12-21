---

title: "mq_unlink(2)"
name: "mq_unlink"
section: "2"
letter: "m"
url: "/docs/linux/man/2-mq_unlink/"
description: "mq_unlink – remove a message queue"
---

<p>mq_unlink – remove a message queue</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mqueue.h&gt;
int mq_unlink(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>mq_unlink</b>() removes the specified message queue <i>name</i>. The message queue name is removed immediately. The queue itself is destroyed once any other processes that have the queue open close their descriptors referring to the queue.</p> <h2>RETURN VALUE</h2>
<p>On success <b>mq_unlink</b>() returns 0; on error, -1 is returned, with <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>The caller does not have permission to unlink this message queue.</dd> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd><i>name</i> was too long.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>There is no message queue with the given <i>name</i>.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mq_unlink ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mq_close/">mq_close</a></b>(3), <b><a href="/docs/linux/man/3-mq_getattr/">mq_getattr</a></b>(3), <b><a href="/docs/linux/man/3-mq_notify/">mq_notify</a></b>(3), <b><a href="/docs/linux/man/3-mq_open/">mq_open</a></b>(3), <b><a href="/docs/linux/man/3-mq_receive/">mq_receive</a></b>(3), <b><a href="/docs/linux/man/3-mq_send/">mq_send</a></b>(3), <b><a href="/docs/linux/man/7-mq_overview/">mq_overview</a></b>(7)</p>
