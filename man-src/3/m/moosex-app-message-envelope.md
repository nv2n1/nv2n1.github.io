---
title: "MooseX::App::Message::Envelope(3)"
name: "moosex-app-message-envelope"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-app-message-envelope/"
description: "MooseX::App::Message::Envelope – Message presented to the user"
---

<p>MooseX::App::Message::Envelope – Message presented to the user</p> <h2>DESCRIPTION</h2>
<p>Whenever MooseX::App needs to pass a message to the user, it does so by generating a MooseX::App::Message::Envelope object. The object usually contains one or more blocks (MooseX::App::Message::Block) and can be easily stringified.</p>
<p>Usually a MooseX::App::Message::Envelope object is generated and returned by the new_with_command method in MooseX::App::Base if there is an error or if the user requests help.</p>
<p>To avoid useless object type checks when working with this method, MooseX::App::Message::Envelope follows the Null-class pattern. So you can do this, no matter if new_with_command fails or not:</p>

<pre> MyApp-&gt;new_with_command-&gt;some_method-&gt;only_called_if_successful;
</pre>
<p>If</p> <h2>METHODS</h2> <h3>stringify</h3>
<p>Stringifies the messages</p> <h3>overload</h3>
<p>This method is called whenever the object is stringified via overload. In this case it prints the message on either STDERR or STDOUT, and exits the process with the given exitcode (if any).</p> <h3>add_block</h3>
<p>Adds a new message block. Param must be a MooseX::App::Message::Block</p> <h3>list_blocks</h3>
<p>Returns a list on message blocks.</p> <h3>blocks</h3>
<p>Message block accessor.</p> <h3>exitcode</h3>
<p>Exitcode accessor.</p> <h3>has_exitcode</h3>
<p>Check if exitcode is set.</p> <h3>OVERLOAD</h3>
<p>Stringification of this object is overloaded.</p> <h3>AUTOLOAD</h3>
<p>You can call any method on the message class.</p>
