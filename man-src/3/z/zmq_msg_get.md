---
title: "zmq_msg_get(3)"
name: "zmq_msg_get"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_msg_get/"
description: "zmq_msg_get – get message property"
---

<p>zmq_msg_get – get message property</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_msg_get (zmq_msg_t *message, int
    property);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_msg_get()</i> function shall return the value for the property specified by the <i>property</i> argument for the message pointed to by the <i>message</i> argument.</p>
<p>The following properties can be retrieved with the <i>zmq_msg_get()</i> function:</p>
<p><b>ZMQ_MORE</b></p>
<p>Indicates that there are more message frames to follow after the <i>message</i>.</p>
<p><b>ZMQ_SRCFD</b></p>
<p>Returns the file descriptor of the socket the <i>message</i> was read from. This allows application to retrieve the remote endpoint via <i><a href="/docs/linux/man/2-getpeername/">getpeername</a>(2)</i>. Be aware that the respective socket might be closed already, reused even. Currently only implemented for TCP sockets.</p>
<p><b>ZMQ_SHARED</b></p>
<p>Indicates that a message MAY share underlying storage with another copy of this message.</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_msg_get()</i> function shall return the value for the property if successful. Otherwise it shall return -1 and set <i>errno</i> to one of the values defined below.</p> <h2>ERRORS</h2>
<p><b>EINVAL</b></p>
<p>The requested <i>property</i> is unknown.</p> <h2>EXAMPLE</h2>
<p><b>Receiving a multi-frame message</b>.</p>
 <pre>zmq_msg_t frame;
while (true) {
    //  Create an empty 0MQ message to hold the message frame
    int rc = zmq_msg_init (&amp;frame);
    assert (rc == 0);
    //  Block until a message is available to be received from socket
    rc = zmq_msg_recv (socket, &amp;frame, 0);
    assert (rc != -1);
    if (zmq_msg_get (&amp;frame, ZMQ_MORE))
        fprintf (stderr, &quot;more\n&quot;);
    else {
        fprintf (stderr, &quot;end\n&quot;);
        break;
    }
    zmq_msg_close (&amp;frame);
}</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_msg_set/">zmq_msg_set</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_init/">zmq_msg_init</a></b>(3) <b><a href="/docs/linux/man/3-zmq_msg_close/">zmq_msg_close</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
