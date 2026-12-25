---

title: "zmq_proxy_steerable(3)"
name: "zmq_proxy_steerable"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zmq_proxy_steerable/"
description: "zmq_proxy_steerable – built-in 0MQ proxy with control flow"
---

<p>zmq_proxy_steerable – built-in 0MQ proxy with control flow</p> <h2>SYNOPSIS</h2>
<pre><code>int zmq_proxy_steerable (const void
    *frontend, const void *backend,
    const void *capture, const void
    *control);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>zmq_proxy_steerable()</i> function is a variant of the <i>zmq_proxy()</i> function. It accepts a fourth <i>control</i> socket. When the <i>control</i> socket is <i>NULL</i> the two functions operate identically.</p>
<p>When a <i>control</i> socket of type <i>REP</i> is provided to the proxy function the application may send commands to the proxy. The following commands are supported.</p>
<p><i>PAUSE</i></p>
<p>The proxy will cease transferring messages between its endpoints.</p>
<p><i>RESUME</i></p>
<p>The proxy will resume transferring messages between its endpoints.</p>
<p><i>TERMINATE</i></p>
<p>The proxy function will exit with a return value of 0.</p>
<p><i>STATISTICS</i></p>
<p>The proxy behavior will remain unchanged and reply with a set of simple summary values of the messages that have been sent through the proxy as described next.</p>
<p>There are eight statistics values, each of size <i>uint64_t</i> in the multi-part message reply to the <i>STATISTICS</i> command. These are:</p>

<p>•number of messages received by the frontend socket</p>

<p>•number of bytes received by the frontend socket</p>

<p>•number of messages sent by the frontend socket</p>

<p>•number of bytes sent by the frontend socket</p>

<p>•number of messages received by the backend socket</p>

<p>•number of bytes received by the backend socket</p>

<p>•number of messages sent by the backend socket</p>

<p>•number of bytes sent by the backend socket</p> <h2>RETURN VALUE</h2>
<p>The <i>zmq_proxy_steerable()</i> function returns 0 if TERMINATE is received on its control socket. Otherwise, it returns -1 and errno set to ETERM or EINTR (the 0MQ context associated with either of the specified sockets was terminated) or EFAULT (the provided frontend or backend was invalid).</p> <h2>EXAMPLE</h2>
<p><b>Create a function to run the proxy</b>.</p>
 <pre>// Create the frontend and backend sockets to be proxied
void *frontend = zmq_socket (context, ZMQ_ROUTER);
void *backend = zmq_socket (context, ZMQ_DEALER);
// Create the proxy control socket
void *control = zmq_socket (context, ZMQ_REP);
// Bind the sockets.
zmq_bind (frontend, &quot;tcp://*:5555&quot;);
zmq_bind (backend, &quot;tcp://*:5556&quot;);
zmq_bind (control, &quot;tcp://*:5557&quot;);
zmq_proxy_steerable(frontend, backend, NULL, control);</pre> <p><b>Code in another thread/process to steer the proxy.</b>.</p>
 <pre>void *control = zmq_socket (context, ZMQ_REQ);
zmq_connect (control, &quot;tcp://*:5557&quot;);
zmq_msg_t msg;
zmq_send (control, &quot;PAUSE&quot;, 5, 0);
zmq_msg_recv (&amp;msg, control, 0));
zmq_send (control, &quot;RESUME&quot;, 6, 0);
zmq_msg_recv (&amp;msg, control, 0));
zmq_send (control, &quot;STATISTICS&quot;, 10, 0);
while (1) {
    zmq_msg_recv (&amp;msg, control, 0));
    printf(&quot; %lu&quot;, *(uint64_t *)zmq_msg_data (&amp;msg));
    if (!zmq_msg_get (&amp;msg, ZMQ_MORE))
        break;
}
printf(&quot;\n&quot;);
zmq_send (control, &quot;TERMINATE&quot;, 9, 0);
zmq_msg_recv (&amp;msg, control, 0));
zmq_close(frontend);
zmq_close(backend);
zmq_close(control);</pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-zmq_proxy/">zmq_proxy</a></b>(3) <b><a href="/docs/linux/man/3-zmq_bind/">zmq_bind</a></b>(3) <b><a href="/docs/linux/man/3-zmq_connect/">zmq_connect</a></b>(3) <b><a href="/docs/linux/man/3-zmq_socket/">zmq_socket</a></b>(3) <b><a href="/docs/linux/man/7-zmq/">zmq</a></b>(7)</p> <h2>AUTHORS</h2>
<p>This page was written by the 0MQ community. To make a change please read the 0MQ Contribution Policy at <b>http://www.zeromq.org/docs:contributing</b>.</p>
