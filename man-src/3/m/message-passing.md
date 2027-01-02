---
title: "Message::Passing(3)"
name: "message-passing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing/"
description: "Message::Passing – a simple way of doing messaging."
---

<p>Message::Passing – a simple way of doing messaging.</p> <h2>SYNOPSIS</h2>
<pre><code>    message-pass --input STDIN --output STDOUT
    {"foo": "bar"}
    {"foo":"bar"}</code></pre><h2>DESCRIPTION</h2>
<p>A library for building high performance, loosely coupled and reliable/resilient applications, structured as small services which communicate over the network by passing messages.</p> <h3>BASIC PREMISE</h3>
<p>You have data for discrete events, represented by a hash (and serialized as JSON).</p>
<p>This could be a text log line, an audit record of an API event, a metric emitted from your application that you wish to aggregate and process - anything that can be a simple hash really..</p>
<p>You want to be able to shove these events over the network easily, and aggregate them / filter and rewrite them / split them into worker queues.</p>
<p>This module is designed as a simple framework for writing components that let you do all of these things, in a simple and easily extensible manor.</p>
<p>For a practical example, You generate events from a source (e.g. ZeroMQ output of logs and performance metrics from your Catalyst FCGI or Starman workers) and run one script that will give you a central application log file, or push the logs into Elasticsearch.</p>
<p>There are a growing set of components you can plug together to make your solution.</p>
<p>Getting started is really easy - you can just use the &quot;message-pass&quot; command installed by the distribution. If you have a common config that you want to repeat, or you want to write your own server which does something more flexible than the normal script allows, then see Message::Passing::DSL.</p>
<p>To dive straight in, see the documentation for the command line utility message-pass, and see the examples in Message::Passing::Manual::Cookbook.</p>
<p>For more about how the system works, see Message::Passing::Manual::Concepts.</p> <h2>COMPONENTS</h2>
<p>Below is a non-exhaustive list of components available.</p> <h3>INPUTS</h3>
<p>Inputs receive data from a source (usually a network protocol).</p>
<p>They are responsible for decoding the data into a hash before passing it onto the next stage.</p>
<p>Inputs include:</p>
<dl> 
<dt>Message::Passing::Input::STDIN</dt> 
 
<dt>Message::Passing::Input::ZeroMQ</dt> 
 
<dt>Message::Passing::Input::STOMP</dt> 
 
<dt>Message::Passing::Input::AMQP</dt> 
 
<dt>Message::Passing::Input::Syslog</dt> 
 
<dt>Message::Passing::Input::Redis</dt> 
 
<dt>Message::Passing::Input::Test</dt> 

</dl>
<p>You can easily write your own input, just use AnyEvent, and consume Message::Passing::Role::Input.</p> <h3>FILTER</h3>
<p>Filters can transform a message in any way.</p>
<p>Examples include:</p>
<dl> 
<dt>Message::Passing::Filter::Null - Returns the input unchanged.</dt> 
 
<dt>Message::Passing::Filter::All - Stops any messages it receives from being passed to the output. I.e. literally filters all input out.</dt> 
 
<dt>Message::Passing::Filter::T - Splits the incoming message to multiple outputs.</dt> 

</dl>
<p>You can easily write your own filter, just consume Message::Passing::Role::Filter.</p>
<p>Note that filters can be chained, and a filter can return undef to stop a message being passed to the output.</p> <h3>OUTPUTS</h3>
<p>Outputs send data to somewhere, i.e. they consume messages.</p>
<dl> 
<dt>Message::Passing::Output::STDOUT</dt> 
 
<dt>Message::Passing::Output::AMQP</dt> 
 
<dt>Message::Passing::Output::STOMP</dt> 
 
<dt>Message::Passing::Output::ZeroMQ</dt> 
 
<dt>Message::Passing::Output::WebHooks</dt> 
 
<dt>Message::Passing::Output::Search::Elasticsearch</dt> 
 
<dt>Message::Passing::Output::Redis</dt> 
 
<dt>Message::Passing::Output::Test</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Manual - The manual (contributions cherished).</dt> 
 
<dt>&lt;http://www.slideshare.net/bobtfish/messaging-interoperability-and-log-aggregation-a-new-framework&gt; - Slide deck!</dt> 
 
<dt>Log::Message::Structured - For creating your log messages.</dt> 
 
<dt>Log::Dispatch::Message::Passing - use Message::Passing outputs from Log::Dispatch.</dt> 

</dl> <h2>THIS MODULE</h2>
<p>This is a simple MooX::Options script, with one input, one filter and one output. To build your own similar scripts, see:</p>
<dl> 
<dt>Message::Passing::DSL - To declare your message chains.</dt> 
 
<dt>Message::Passing::Role::CLIComponent - To provide &quot;foo&quot; and &quot;foo_options&quot; attribute pairs.</dt> 
 
<dt>Message::Passing::Role::Script - To provide daemonization features.</dt> 

</dl> <h3>METHODS</h3>
<p><i>build_chain</i></p>
<p>Builds and returns the configured chain of input =&gt; filter =&gt; output.</p>
<p><i>start</i></p>
<p>Class method to call the run_message_server function with the results of having constructed an instance of this class, parsed command line options and constructed a chain.</p>
<p>This is the entry point for the script.</p> <h2>AUTHOR</h2>
<p>Tomas (t0m) Doran &lt;bobtfish@bobtfish.net&gt;</p> <h2>SUPPORT</h2> <h3>Bugs</h3>
<p>Please log bugs at rt.cpan.org. Each distribution has a bug tracker link in its metacpan.org page.</p> <h3>Discussion</h3>
<p>#message-passing on irc.perl.org.</p> <h3>Source code</h3>
<p>Source code for all modules is available at &lt;http://github.com/suretec&gt; and forks/patches are very welcome.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright Suretec Systems Ltd. 2012.</p>
<p>Logstash (upon which many ideas for this project are based, but from which we do not reuse any code) is copyright 2010 Jorden Sissel.</p> <h2>LICENSE</h2>
<p>GNU Library General Public License, Version 2.1</p>
