---
title: "NanoMsg::Raw::Message(3)"
name: "nanomsg-raw-message"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nanomsg-raw-message/"
description: "NanoMsg::Raw::Message – Message buffer for NanoMsg::Raw"
---

<p>NanoMsg::Raw::Message – Message buffer for NanoMsg::Raw</p> <h2>SYNOPSIS</h2>
<pre><code>    use NanoMsg::Raw;
    {
        my $msg = nn_allocmsg(3, 0);
        $msg-&gt;copy('foo');
        nn_send($sock, $msg);
    }
    {
        nn_recv($sock, my $buf);
        warn $buf;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Instances of this class represent a message buffer allocated by nanomsg. New empty buffers can be allocated using &quot;nn_allocmsg&quot;. Both &quot;nn_recv&quot; and &quot;nn_recvmsg&quot; can be used to allocate buffers initialised with the contents of a received message.</p>
<p>&quot;NanoMsg::Raw::Message&quot;s can be used to send and receive data in a zero-copy fashion.</p>
<p>When using a message instance as a string, its overloading will produce a string containing a copy of the buffer content.</p>
<p>A string pointing to the actual buffer content, without having to create a copy of it, can be obtained by dereferencing the message instance as a scalar.</p>
<dl> 
<dt>copy($data)</dt> 
<dd> <pre>    $msg-&gt;copy('foo');
    </pre> <p>Copies $data to the beginning of the buffer. If the data is larger than the space allocated for the buffer, an exception will be thrown.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>NanoMsg::Raw</p>
