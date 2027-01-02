---
title: "Message::Passing::Role::Filter(3)"
name: "message-passing-role-filter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-filter/"
description: "Message::Passing::Role::Filter – Simple abstraction for filtering messages"
---

<p>Message::Passing::Role::Filter – Simple abstraction for filtering messages</p> <h2>SYNOPSIS</h2>
<pre><code>    package My::Filter;
    use Moo;
    use namespace::clean -except =&gt; 'meta';
    with 'Message::Passing::Role::Filter';
    sub filter {
        my ($self, $message) = @_;
        # Do something with $message
        return $message; # Or return undef to halt message!
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Both a producer and a consumer of messages, able to filter out messages based upon their contents, or permute the structure of messages.</p> <h2>REQUIRED METHODS</h2> <h3>filter</h3>
<p>Called to filter the message. Returns the mangled message.</p>
<p>Note if you return undef then the message is not propagated further up the chain, which may be used for filtering out unwanted messages.</p> <h2>REQUIRED ATTRIBUTES</h2> <h3>output_to</h3>
<p>From Message::Passing::Role::Input.</p> <h2>METHODS</h2> <h3>consume</h3>
<p>Consumers a message, calling the filter method provided by the user with the message.</p>
<p>In the case where the filter returns a message, outputs the message to the next step in the chain.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing</dt> 
 
<dt>Message::Passing::Manual::Concepts</dt> 

</dl> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
