---
title: "zmq_msg_copy(3)"
name: "zmq_msg_copy"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_copy/"
description: "zmq_msg_copy – copy content of a message to another message"
---

<p>zmq_msg_copy – copy content of a message to another message</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_copy (zmq_msg_t *dest,
    zmq_msg_t *src);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_copy()</i> function shall copy the message object referenced by <i>src</i> to the message object referenced by <i>dest</i>. The original content of <i>dest</i>, if any, shall be released. You must initialise <i>dest</i> before copying to it.</p>

<p><br/>
<b>Caution</b></p><p>The implementation may choose not to physically copy the message content, rather to share the underlying buffer between <i>src</i> and <i>dest</i>. Avoid modifying message content after a message has been copied with <i>zmq_msg_copy()</i>, doing so can result in undefined behaviour. If what you need is an actual hard copy, initialize a new message using <i>zmq_msg_init_buffer()</i> with the message content.</p>
 
<p><br/>
<b>Caution</b></p><p>Never access <i>zmq_msg_t</i> members directly, instead always use the <i>zmq_msg</i> family of functions.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_copy()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EFAULT</b></p>
<p>Invalid message.</p> <h2>EXAMPLE</h2>
<p><b>Copying a message</b>.</p>
 <pre>zmq_msg_t msg;
zmq_msg_init_buffer (&amp;msg, &quot;Hello, World&quot;, 12);
zmq_msg_t copy;
zmq_msg_init (&amp;copy);
zmq_msg_copy (&amp;copy, &amp;msg);
...
zmq_msg_close (&amp;copy);
zmq_msg_close (&amp;msg);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_move/">zmq_msg_move</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b>zmq_msg_init_buffer</b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init_data/">zmq_msg_init_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
