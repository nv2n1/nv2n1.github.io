---
title: "Message::Passing::Manual::Components(3)"
name: "message-passing-manual-components"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-manual-components/"
description: "Message::Passing::Manual::Components – Writing inputs, outputs and filters"
---

<p>Message::Passing::Manual::Components – Writing inputs, outputs and filters</p> <h2>Writing your own scripts</h2>
<p>The supplied message-pass script is useful for testing, and is also fine for production use in simple cases, however, for less simple cases (for example scripts with multiple inputs or outputs), then the default script isn't suitable.</p> <h3>Like the message-pass script</h3>
<p>If you just want to override some of the behavior of the message-pass script, to provide different details etc, then this is easy to do by subclassing the script.</p>
<p>An example of doing this is:</p>

<pre>    package Message::Passing::Script::WebHooks;
    use Moo;
    use MooX::Options;
    use namespace::clean -except =&gt; 'meta';
    extends 'Message::Passing';
    option '+encoder' =&gt; (
        init_arg =&gt; undef,
        default =&gt; '+Message::Passing::Filter::Encoder::Null',
        nogetopt =&gt; 1,
    );
    option '+output' =&gt; (
        nogetopt =&gt; 1,
    );
    __PACKAGE__-&gt;start( output =&gt; 'WebHooks' ) unless caller;
</pre>
<p>This shows overriding the default command line options, as this script is dedicated to Message::Passing::Output::WebHooks.</p> <h3>Different scripts</h3>
<p>If you want a more complex example, rather than just overriding some of the functionality from the default script, then you're better off writing your own script.</p>
<p>See Message::Passing::Role::Script, for a basic role you are likely to want to use to do this. You'll also want to use Message::Passing::DSL, as shown in the example documentation for the script role.</p>
<p>If you are writing your own script, want some components to be completely configurable (as per the default script), then see Message::Passing::Role::CLIComponent, which implements attributes to help you do this in the same way as the normal script (i.e. &quot;thing&quot;, and &quot;thing_options&quot;).</p> <h2>Writing Filters</h2>
<p>A filter is just a class which consumes both Message::Passing::Role::Input and Message::Passing::Role::Output.</p>
<p>Simple filters can just consume Message::Passing::Role::Filter, and implement a &quot;filter&quot; method. Please see the documentation for that Role for more information.</p>
<p>More complex filters can compose the input and output roles themselves, and consume / emit messages as they choose. For a simple example of this type of filter, see Message::Passing::Filter::Delay.</p> <h3>Encoders and Decoders</h3>
<p>Encoders and Decoders are just implemented the same as standard filters.</p>
<p>The only difference is the default namespace supplied by the DSL, which appends &quot;Encoder::&quot; or &quot;Decoder::&quot; to the standard filter prefix.</p> <h2>Writing Inputs and Outputs</h2>
<p>The interface for both inputs and outputs is conceptually very simple, however there are some gotchas to watch out for... which are described below.</p> <h3>Use common attributes.</h3>
<p>Please try to keep the names of your component's attributes coping with the other inputs and outputs in the framework.</p>
<p>To help with this, a number of simple roles with attributes you may want are included in the distribution:</p>
<dl> 
<dt>Message::Passing::Role::HasHostnameAndPort</dt> 
 
<dt>Message::Passing::Role::HasUsernameAndPassword</dt> 

</dl> <h3>MUST by asynchronous.</h3>
<p>Your input or output <b>MUST NOT</b> block in the course of its normal operation. You should use AnyEvent to make your input or output asynchronous.</p>
<p>If you are trying to convert a synchronous module into being an input, then you can often make it 'asynchronous enough' by grabbing the file descriptor and setting up an IO watcher on it. Message::Passing::Input::Freeswitch is an example of an input implemented like this.</p> <h3>Connecting to a server.</h3>
<p>If your input or output connects to a server, you should be using the connection manager role supplied to manage this connection, rather than trying to manage it in your component directly.</p>
<p>This is so that users can have multiple inputs and outputs which share the same connection, which is both possible and desirable with a number of protocols.</p>
<p>Roles are provided to help component authors with this, please see the documentation in:</p>
<dl> 
<dt>Message::Passing::Role::HasAConnection - for your component</dt> 
 
<dt>Message::Passing::Role::ConnectionManager - to implement your connection manager</dt> 

</dl>
<p>For example code using these roles, see Message::Passing::STOMP, which implements a simple example.</p> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
