---
title: "Tirex::Message(3)"
name: "tirex-message"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-message/"
description: "Tirex::Message – A message"
---

<p>Tirex::Message – A message</p> <h2>SYNOPSIS</h2>
<pre><code>my $msg = Tirex::Message-&gt;new( ... );</code></pre><h2>DESCRIPTION</h2>
<p>Messages are used to exchange requests and replies between different components of the Tirex system.</p>
<p>&quot;On the wire&quot; they consist of several lines (separated by an optional carriage return and a newline). Each line has the form &quot;key=value&quot;. No spaces are allowed before or after the key or equals sign.</p> <h2>METHODS</h2> <h3>Tirex::Message-&gt;new( type =&gt; '...', field1key =&gt; &quot;field2value&quot;, ... )</h3>
<p>Create new message. You always need a type for the message, all other fields are optional.</p>
<p>Will croak if there is no type given.</p> <h3>Tirex::Message-&gt;new_from_string(&quot;type=foo\nbar=baz\n&quot;);</h3>
<p>Create message object from string.</p> <h3>Tirex::Message-&gt;new_from_socket($socket)</h3>
<p>Read a datagram from given socket and create new message from it.</p> <h3>$msg-&gt;reply([RESULT[, ERRMSG]])</h3>
<p>Create new message with reply to old one. If RESULT is not given it defaults to 'ok'. If ERRMSG is given, it is attached to the message.</p>
<p>You can't send a reply to a reply, so if the original message contains a 'result' field, this method croaks.</p> <h3>$msg-&gt;<b>serialize()</b></h3>
<p>Serialize this message into a string with lines of the format key=value.</p>
<p>If a value is undefined the field is not added.</p> <h3>$msg-&gt;<b>to_s()</b></h3>
<p>Return string version of this message, for instance for debugging. Format is key=value separated by spaces.</p>
<p>If a value is undefined the field is not added.</p> <h3>$msg-&gt;send($socket, $dest)</h3>
<p>Send message through $socket to $dest.</p> <h3>$msg-&gt;<b>to_metatile()</b></h3>
<p>Create metatile from message.</p>
<p>Croaks when the message can't be made into a valid metatile.</p> <h3>$msg-&gt;<b>ok()</b></h3>
<p>Is this message a positive reply (contains 'result=ok')?</p> <h3>$msg-&gt;<b>unknown_message_type()</b></h3>
<p>Is this an error message for an unknown message type (contains 'result=error_unknown_command')?</p>
