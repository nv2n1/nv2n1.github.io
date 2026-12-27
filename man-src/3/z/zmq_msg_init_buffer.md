---
title: "zmq_msg_init_buffer(3)"
name: "zmq_msg_init_buffer"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_init_buffer/"
description: "zmq_msg_init_buffer – initialise 0MQ message with buffer copy"
---

<p>zmq_msg_init_buffer – initialise 0MQ message with buffer copy</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_init_buffer (zmq_msg_t *msg, const void *buf, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_init_buffer()</i> function shall allocate any resources required to store a message <i>size</i> bytes long and initialise the message object referenced by <i>msg</i> to represent a copy of the buffer referenced by the <i>buf</i> and <i>size</i> arguments.</p>
<p>The implementation shall choose whether to store message content on the stack (small messages) or on the heap (large messages).</p>

<p><br/>
<b>Caution</b></p><p>Never access <i>zmq_msg_t</i> members directly, instead always use the <i>zmq_msg</i> family of functions.</p>
 
<p><br/>
<b>Caution</b></p><p>The functions <i>zmq_msg_init()</i>, <i>zmq_msg_init_data()</i>, <i>zmq_msg_init_buffer()</i> and <i>zmq_msg_init_buffer()</i> are mutually exclusive. Never initialise the same <i>zmq_msg_t</i> twice.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_init_buffer()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ENOMEM</b></p>
<p>Insufficient storage space is available.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_init_data/">zmq_msg_init_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_data/">zmq_msg_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_size/">zmq_msg_size</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
