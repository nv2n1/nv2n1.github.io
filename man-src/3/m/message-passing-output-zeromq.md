---
title: "Message::Passing::Output::ZeroMQ(3)"
name: "message-passing-output-zeromq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-output-zeromq/"
description: "Message::Passing::Output::ZeroMQ – output messages to ZeroMQ."
---

<p>Message::Passing::Output::ZeroMQ – output messages to ZeroMQ.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Message::Passing::Output::ZeroMQ;
    my $logger = Message::Passing::Output::ZeroMQ-&gt;new;
    $logger-&gt;consume({data =&gt; { some =&gt; 'data'}, '@metadata' =&gt; 'value' });
    # Or see Log::Dispatch::Message::Passing for a more 'normal' interface to
    # simple logging.
    # Or use directly on command line:
    message-passing --input STDIN --output ZeroMQ --output_options \
        '{"connect":"tcp://192.168.0.1:5552"}'
    {"data":{"some":"data"},"@metadata":"value"}</code></pre><h2>DESCRIPTION</h2>
<p>A Message::Passing ZeroMQ output class.</p>
<p>Can be used as part of a chain of classes with the message-passing utility, or directly as a logger in normal perl applications.</p> <h2>ATTRIBUTES</h2>
<p>See &quot;CONNECTION ATTRIBUTES&quot; in Message::Passing::ZeroMQ.</p> <h3>subscribe_delay</h3>
<p>Time in floating seconds to sleep to ensure the receiving socket has subscribed. This is the longest the sleep might take.</p>
<p>See the slow-joiner problem: &lt;http://zguide.zeromq.org/page:all#Getting-the-Message-Out&gt;.</p>
<p>DEFAULT: 0.2 seconds</p> <h2>METHODS</h2> <h3>consume ($msg)</h3>
<p>Sends a message, as-is. This means that you must have encoded the message to a string before sending it. The &quot;message-pass&quot; utility will do this for you into JSON, or you can do it manually as shown in the example in Message::Passing::ZeroMQ.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::ZeroMQ</dt> 
 
<dt>Message::Passing::Input::ZeroMQ</dt> 
 
<dt>Message::Passing</dt> 
 
<dt>ZeroMQ</dt> 
 
<dt>&lt;http://www.zeromq.org/&gt;</dt> 

</dl> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
