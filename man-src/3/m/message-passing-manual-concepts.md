---
title: "Message::Passing::Manual::Concepts(3)"
name: "message-passing-manual-concepts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-manual-concepts/"
description: "Message::Passing::Manual::Concepts – The concepts behind the framework"
---

<p>Message::Passing::Manual::Concepts – The concepts behind the framework</p> <h2>DESCRIPTION</h2>
<p>This framework tries to be a simplifying layer over message passing, allowing you to easily make the networking parts of message passing become just configuration. This allows you to concentrate on the hard parts (i.e. your application, not the message passing).</p> <h2>COMPONENTS AND CHAINS</h2>
<p>There are only a few core concepts to grasp to use the framework. We'll start with the component types, and then move onto chains.</p>
<p>There are only three types of components:</p> <h3>OUTPUTS</h3>
<p>An output is simply a class with a &quot;consume&quot; method. This will be called with a message as its only parameter, like this:</p>

<pre>    $output-&gt;consume($message);
</pre>
<p>Outputs are expected to compose Message::Passing::Role::Output.</p> <h3>INPUTS</h3>
<p>An input is simply a class with an &quot;output_to&quot; attribute. Your code just calls the consume method on its output, like this:</p>

<pre>    $self-&gt;output_to-&gt;consume($message);
</pre>
<p>Inputs are expected to compose Message::Passing::Role::Input which provides this attribute, and use the &quot;BUILD&quot; method from Moo to do any work needed to start listening for events.</p> <h3>FILTER</h3>
<p>A filter is just a combination of an output and input. Some (or all) of the messages consumed by the input are sent on to the output.</p>
<p>An optional Message::Passing::Role::Filter is supplied, allowing you to provide a simple filter method:</p>

<pre>    with 'Message::Passing::Role::Filter';
    sub filter {
        my ($self, $message) = @_;
        return $message; # Or return undef to drop it
    }
</pre>
<p>However, you can write a filter manually as:</p>

<pre>    with qw/
        Message::Passing::Role::Input
        Message::Passing::Role::Output
    /;
    sub consume {
        my ($self, $message) = @_;
        # Do something to $message here
        $self-&gt;output_to-&gt;consume($message);
    }
</pre>
<p>As you've hopefully guessed by now, a &quot;chain&quot; is just an input, outputting to zero or more filters, which output to an output.</p> <h2>DSL</h2>
<p>So, this is all pretty easy, and you already know enough to pick up some components and use them! For example:</p>

<pre>    use Message::Passing::Input::FileTail;
    use Message::Passing::Output::STDOUT;
    Message::Passing::Input::FileTail-&gt;new(
        filename =&gt; $ARGV[0],
        output_to =&gt; Message::Passing::Output::STDOUT-&gt;new,
    );
    AnyEvent-&gt;condvar-&gt;recv; # Enter event loop
</pre>
<p>There you go - you're tailing a file to screen - however you could just as easily by sending it over the network with ZeroMQ or any other output.</p>
<p>This is, however, a bit ugly! If you're building a chain of several filters, or you have several inputs being multiplexed into one output, then the code gets ugly fast.</p>
<p>To make it easy to build chains of processing, and your own scripts, a simple DSL is provided. The example above becomes:</p>

<pre>    use Message::Passing::DSL;
    run_message_server message_chain {
        input file =&gt; (
            class =&gt; 'FileTail',
            output_to =&gt; 'stdout',
        );
        output stdout =&gt; (
            class =&gt; 'STDOUT',
        );
    };
</pre> <h2>Event loop</h2>
<p>AnyEvent has been mentioned, and it's expected that scripts will use a supported event loop. This implies that your code is asynchronous, which is generally fine - however it should be noted that doing any long operation (non trivial database queries) will block the entire server - meaning no events will be processed.</p>
<p>In cases such as these, running a pool of worker processes to distribute the blocking jobs is more appropriate, and easy to wire up (on one or more hosts). This is documented more fully in Message::Passing::Manual::Workers</p> <h2>ZeroMQ</h2>
<p>ZeroMQ is the recommended transport for messages, and Message::Passing::Output::ZeroMQ is designed to work inside a traditional synchronous application. This means that you can emit messages into ZeroMQ without blocking your application, or having to use or run the AnyEvent event loop.</p> <h2>SEE ALSO</h2> <h3>Message::Passing::Manual::Cookbook</h3>
<p>Recipies for achieving common tasks</p> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
