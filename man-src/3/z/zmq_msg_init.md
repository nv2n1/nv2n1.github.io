---
title: "zmq_msg_init(3)"
name: "zmq_msg_init"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_init/"
description: "zmq_msg_init – initialise empty 0MQ message"
---

<p>zmq_msg_init – initialise empty 0MQ message</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_init (zmq_msg_t *msg);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_init()</i> function shall initialise the message object referenced by <i>msg</i> to represent an empty message. This function is most useful when called before receiving a message with <i>zmq_msg_recv()</i>.</p>

<p><br/>
<b>Caution</b></p><p>Never access <i>zmq_msg_t</i> members directly, instead always use the <i>zmq_msg</i> family of functions.</p>
 
<p><br/>
<b>Caution</b></p><p>The functions <i>zmq_msg_init()</i>, <i>zmq_msg_init_data()</i>, <i>zmq_msg_init_size()</i> and <i>zmq_msg_init_buffer()</i> are mutually exclusive. Never initialise the same <i>zmq_msg_t</i> twice.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_init()</i> function always returns zero.</p> <h2>ERRORS</h2>
<p>No errors are defined.</p> <h2>EXAMPLE</h2>
<p><b>Receiving a message from a socket</b>.</p>
 <pre>zmq_msg_t msg;
rc = zmq_msg_init (&amp;msg);
assert (rc == 0);
int nbytes = zmq_msg_recv (socket, &amp;msg, 0);
assert (nbytes != -1);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b>zmq_msg_init_buffer</b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_data/">zmq_msg_init_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_data/">zmq_msg_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_size/">zmq_msg_size</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
