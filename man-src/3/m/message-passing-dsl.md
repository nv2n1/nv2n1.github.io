---
title: "Message::Passing::DSL(3)"
name: "message-passing-dsl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-dsl/"
description: "Message::Passing::DSL – An easy way to make chains of Message::Passing components."
---

<p>Message::Passing::DSL – An easy way to make chains of Message::Passing components.</p> <h2>SYNOPSIS</h2>
<pre><code>    package mylogcollectorscript;
    use Moo;
    use MooX::Options;
    use Message::Passing::DSL;
    use MooX::Types::MooseLike::Base qw/ Str /;
    use namespace::clean -except =&gt; [qw( meta _options_data _options_config )];
    with 'Message::Passing::Role::Script';
    option socket_bind =&gt; (
        is =&gt; 'ro',
        isa =&gt; Str,
        default =&gt; sub { 'tcp://*:5558' },
    );
    sub build_chain {
        my $self = shift;
        message_chain {
            output console =&gt; (
                class =&gt; 'STDOUT',
            );
            input zmq =&gt; (
                class =&gt; 'ZeroMQ',
                output_to =&gt; 'console',
                socket_bind =&gt; $self-&gt;socket_bind,
            );
        };
    }
    __PACKAGE__-&gt;start unless caller;
    1;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple to use helper system for writing scripts which implement a Message::Passing server, like the built in message-pass script.</p>
<p>Rather than having to pass instances of an output to each input in the &quot;output_to&quot; attribute, and full class names, you can use short names for component classes, and strings for the &quot;output_to&quot; attribute, the DSL resolves these and deals with instance construction for you.</p>
<p>See example in the SYNOPSIS, and details for the exported sugar functions below.</p> <h3>FUNCTIONS</h3>
<p><i>message_chain</i></p>
<p>Constructs a message chain (i.e. a series of Message::Passing objects feeding into each other), warns about any unused parts of the chain, and returns an array ref to the heads of the chain (i.e. the input class(es)).</p>
<p>Maintains a registry / factory for the log classes, which is used to allow the resolving of symbolic names in the output_to key to function.</p>
<p><i>output</i></p>
<p>Constructs a named output within a chain.</p>

<pre>    message_chain {
        output foo =&gt; ( class =&gt; 'STDOUT' );
        ....
    };
</pre>
<p>Class names will be assumed to prefixed with 'Message::Passing::Output::', unless you prefix the class with + e.g. &quot;+My::Own::Output::Class&quot;</p>
<p><i>encoder</i></p>
<p>Constructs a named encoder within a chain.</p>

<pre>    message_chain {
        encoder fooenc =&gt; ( output_to =&gt; 'out', class =&gt; 'JSON' );
        ....
    };
</pre>
<p>Class names will be assumed to prefixed with 'Message::Passing::Filter::Encoder::', unless you prefix the class with + e.g. &quot;+My::Own::Encoder::Class&quot;</p>
<p><i>filter</i></p>
<p>Constructs a named filter (which can act as both an output and an input) within a chain.</p>

<pre>    message_chain {
        ...
        filter bar =&gt; ( output_to =&gt; 'fooenc', class =&gt; 'Null' );
        ...
    };
</pre>
<p>Class names will be assumed to prefixed with 'Message::Passing::Filter::', unless you prefix the class with + e.g. &quot;+My::Own::Filter::Class&quot;</p>
<p><i>decoder</i></p>
<p>Constructs a named decoder within a chain.</p>

<pre>    message_chain {
        decoder zmq_decode =&gt; ( output_to =&gt; 'filter', class =&gt; 'JSON' );
        ....
    };
</pre>
<p>Class names will be assumed to prefixed with 'Message::Passing::Filter::Decoder::', unless you prefix the class with + e.g. &quot;+My::Own::Encoder::Class&quot;</p>
<p><i>input</i></p>
<p>The last thing in a chain - produces data which gets consumed.</p>

<pre>    message_chain {
        ...
        input zmq =&gt; ( output_to =&gt; 'zmq_decode', class =&gt; 'ZeroMQ', bind =&gt; '...' );
        ....
    }
</pre>
<p>Class names will be assumed to prefixed with 'Message::Passing::Output::', unless you prefix the class with + e.g. &quot;+My::Own::Output::Class&quot;</p>
<p><i>error_log</i></p>
<p>Setup the error logging output. Takes the same arguments as an &quot;input xxx =&gt; ()&quot; block, except without a name.</p>
<p><i>run_message_server</i></p>
<p>This enters the event loop and causes log events to be consumed and processed.</p>
<p>Can be passed a message_chain to run, although this is entirely optional (as all chains which are still in scope will run when the event loop is entered).</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>
