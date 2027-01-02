---
title: "Message::Passing::Role::HasErrorChain(3)"
name: "message-passing-role-haserrorchain"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-haserrorchain/"
description: "Message::Passing::Role::HasErrorChain – A role for components which can report errors"
---

<p>Message::Passing::Role::HasErrorChain – A role for components which can report errors</p> <h2>SYNOPSIS</h2>
<pre><code>    # Note this is an example package, and does not really exist!
    package Message::Passing::Output::ErrorAllMessages;
    use Moo;
    use namespace::clean -except =&gt; 'meta';
    with qw/
        Message::Passing::Role::Output
        Message::Passing::Role::HasErrorChain
    /;
    sub consume {
        my ($self, $message) = @_;
        $self-&gt;error-&gt;consume($message);
    }</code></pre><h2>DESCRIPTION</h2>
<p>Some components can create an error stream in addition to a message stream.</p> <h2>METHODS</h2> <h3>error</h3>
<p>An attribute containing the error chain.</p>
<p>By default, this is a chain of:</p>
<dl> 
<dt>Message::Passing::Filter::Encoder::JSON</dt> 
 
<dt>Message::Passing::Output::STDOUT</dt> 

</dl> <h2>WARNINGS</h2> <h3>ERROR CHAINS CAN LOOP</h3>
<p>If you override the error chain output, be sure that the error chain does not go into your normal log path! This is because if you suddenly have errors in your normal log path, and you then start logging these errors, this causes more errors - causing you to generate a message loop.</p> <h3>ENCODING IN ERROR CHAINS</h3>
<p>If you emit something which cannot be encoded to an error chain then the encoding error will likely be emitted by the error chain - this can again cause loops and other issues.</p>
<p>All components which use error chains should be very careful to output data which they are entirely certain will be able to be encoded.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
