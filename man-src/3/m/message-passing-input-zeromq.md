---
title: "Message::Passing::Input::ZeroMQ(3)"
name: "message-passing-input-zeromq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-input-zeromq/"
description: "Message::Passing::Input::ZeroMQ – input messages from ZeroMQ."
---

<p>Message::Passing::Input::ZeroMQ – input messages from ZeroMQ.</p> <h2>SYNOPSIS</h2>
<pre><code>    message-passing --output STDOUT --input ZeroMQ --input_options '{"socket_bind":"tcp://*:5552"}'</code></pre><h2>DESCRIPTION</h2>
<p>A Message::Passing ZeroMQ input class.</p>
<p>Can be used as part of a chain of classes with the message-passing utility, or directly as an input with Message::Passing::DSL.</p> <h2>ATTRIBUTES</h2>
<p>See &quot;CONNECTION ATTRIBUTES&quot; in Message::Passing::ZeroMQ</p> <h3>subscribe</h3>
<p>If the input socket is a &quot;SUB&quot; socket, then the &quot;ZMQ_SUBSCRIBE&quot; socket option will be set once for each value in the subscribe attribute.</p>
<p>Defaults to '', which means all messages are subscribed to.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::ZeroMQ</dt> 
 
<dt>Message::Passing::Output::ZeroMQ</dt> 
 
<dt>Message::Passing</dt> 
 
<dt>ZeroMQ</dt> 
 
<dt>&lt;http://www.zeromq.org/&gt;</dt> 

</dl> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing::ZeroMQ.</p>
