---
title: "zmq_msg_close(3)"
name: "zmq_msg_close"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_close/"
description: "zmq_msg_close – release 0MQ message"
---

<p>zmq_msg_close – release 0MQ message</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_close (zmq_msg_t
  *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_close()</i> function shall inform the 0MQ infrastructure that any resources associated with the message object referenced by <i>msg</i> are no longer required and may be released. Actual release of resources associated with the message object shall be postponed by 0MQ until all users of the message or underlying data buffer have indicated it is no longer required.</p>
<p>Applications should ensure that <i>zmq_msg_close()</i> is called once a message is no longer required, otherwise memory leaks may occur. Note that this is NOT necessary after a successful <i>zmq_msg_send()</i>.</p>

<p><br/>
<b>Caution</b></p><p>Never access <i>zmq_msg_t</i> members directly, instead always use the <i>zmq_msg</i> family of functions.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_close()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EFAULT</b></p>
<p>Invalid message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b>zmq_msg_init_buffer</b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_data/">zmq_msg_init_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_data/">zmq_msg_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_size/">zmq_msg_size</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
