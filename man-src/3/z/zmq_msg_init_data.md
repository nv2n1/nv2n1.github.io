---
title: "zmq_msg_init_data(3)"
name: "zmq_msg_init_data"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_init_data/"
description: "zmq_msg_init_data – initialise 0MQ message from a supplied buffer"
---

<p>zmq_msg_init_data – initialise 0MQ message from a supplied buffer</p> <h2>SYNOPSIS</h2>
<pre><code>typedef void (zmq_free_fn) (void *data,
    void *hint);
int zmq_msg_init_data (zmq_msg_t *msg,
    void *data, size_t size,
    zmq_free_fn *ffn, void
  *hint);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_init_data()</i> function shall initialise the message object referenced by <i>msg</i> to represent the content referenced by the buffer located at address <i>data</i>, <i>size</i> bytes long. No copy of <i>data</i> shall be performed and 0MQ shall take ownership of the supplied buffer.</p>
<p>If provided, the deallocation function <i>ffn</i> shall be called once the data buffer is no longer required by 0MQ, with the <i>data</i> and <i>hint</i> arguments supplied to <i>zmq_msg_init_data()</i>.</p>

<p><br/>
<b>Caution</b></p><p>Never access <i>zmq_msg_t</i> members directly, instead always use the <i>zmq_msg</i> family of functions.</p>
 
<p><br/>
<b>Caution</b></p><p>The deallocation function <i>ffn</i> needs to be thread-safe, since it will be called from an arbitrary thread.</p>
 
<p><br/>
<b>Caution</b></p><p>If the deallocation function is not provided, the allocated memory will not be freed, and this may cause a memory leak.</p>
 
<p><br/>
<b>Caution</b></p><p>The functions <i>zmq_msg_init()</i>, <i>zmq_msg_init_data()</i>, <i>zmq_msg_init_size()</i> and <i>zmq_msg_init_buffer()</i> are mutually exclusive. Never initialise the same <i>zmq_msg_t</i> twice.</p>
 <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_init_data()</i> function shall return zero if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>ENOMEM</b></p>
<p>Insufficient storage space is available.</p> <h2>EXAMPLE</h2>
<p><b>Initialising a message from a supplied buffer</b>.</p>
 <pre>void my_free (void *data, void *hint)
{
    free (data);
}
    /*  ...  */
void *data = malloc (6);
assert (data);
memcpy (data, &quot;ABCDEF&quot;, 6);
zmq_msg_t msg;
rc = zmq_msg_init_data (&amp;msg, data, 6, my_free, NULL);
assert (rc == 0);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_init_size/">zmq_msg_init_size</a></b>(3) <b>zmq_msg_init_buffer</b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_data/">zmq_msg_data</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_size/">zmq_msg_size</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
