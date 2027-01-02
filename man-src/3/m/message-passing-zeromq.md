---
title: "Message::Passing::ZeroMQ(3)"
name: "message-passing-zeromq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-zeromq/"
description: "Message::Passing::ZeroMQ – input and output messages to ZeroMQ."
---

<p>Message::Passing::ZeroMQ – input and output messages to ZeroMQ.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Terminal 1:
    $ message-passing --input STDIN --output ZeroMQ --output_options '{"connect":"tcp://127.0.0.1:5552"}'
    {"data":{"some":"data"},"@metadata":"value"}
    # Terminal 2:
    $ message-passing --output STDOUT --input ZeroMQ --input_options '{"socket_bind":"tcp://*:5552"}'
    {"data":{"some":"data"},"@metadata":"value"}</code></pre><h2>DESCRIPTION</h2>
<p>A ZeroMQ transport for Message::Passing.</p>
<p>Designed for use as a log transport and aggregation mechanism for perl applications, allowing you to aggregate structured and non-structured log messages across the network in a non-blocking manor.</p>
<p>Clients (I.e. users of the Message::Passing::Output::ZeroMQ class) connect to a server (I.e. a user of the Message::Passing::Input::ZeroMQ class) via ZeroMQ's pub/sub sockets. These are setup to be lossy and non-blocking, meaning that if the log-receiver process is down or slow, then the application will queue a small (and configurable) amount of logs on it's side, and after that log messages will be dropped.</p>
<p>Whilst throwing away log messages isn't a good thing to do, or something that you want to happen regularly, in many (especially web application) contexts, network logging being a single point of failure is not acceptable from a reliability and graceful degradation standpoint.</p>
<p>The application grinding to a halt as a non-essential centralised resource is unavailable (e.g. the log aggregation server) is significantly less acceptable than the loss of non-essential logging data.</p> <h2>HOW TO USE</h2>
<p>In your application emitting messages, you can either use Message::Passing::Output::ZeroMQ directly, or you can use it via Log::Dispatch::Message::Passing.</p>

<pre>    use Log::Dispatch;
    use Log::Dispatch::Message::Passing;
    use Message::Passing::Output::ZeroMQ;
    use Message::Passing::Filter::Encode::JSON;
    my $log = Log::Dispatch-&gt;new;
    $log-&gt;add(Log::Dispatch::Message::Passing-&gt;new(
        name      =&gt; 'myapp_aggregate_log',
        min_level =&gt; 'debug',
        output    =&gt; Message::Passing::Filter::Encode::JSON-&gt;new(
          output_to =&gt; Message::Passing::Output::ZeroMQ-&gt;new(
            connect =&gt; 'tcp://192.168.0.1:5558',
          )
        ),
    ));
    $log-&gt;warn($_) for qw/ foo bar baz /;
</pre>
<p>On your log aggregation server, just run the message-passing utility:</p>

<pre>    message-passing --input ZeroMQ --input_options '{&quot;socket_bind&quot;:&quot;tcp://*:5222&quot;}' \
        --output File --output_options '{&quot;filename&quot;:&quot;/tmp/my_test.log&quot;}'
</pre> <h2>SOCKET TYPES</h2>
<p>ZeroMQ supports multiple socket types, the only ones used in Message::Passing::ZeroMQ are:</p> <h3>PUB/SUB</h3>
<p>Used for general message distribution - you can have either multiple producers (PUB) which connect to one consumer (SUB), or multiple consumers (SUB) which connect to one producer (PUB).</p>
<p>All consumers will get a copy of every message.</p>
<p>In Message::Passing terms, Message::Passing::Input::ZeroMQ is for SUB sockets, and Message::Passing::Output::ZeroMQ is for PUB sockets.</p> <h3>PUSH/PULL</h3>
<p>Used for message distribution. A sever (PUSH) distributes messages between a number of connecting clients (PULL)</p>
<p>In Message::Passing terms, Message::Passing::Input::ZeroMQ is for PULL sockets, and Message::Passing::Output::ZeroMQ is for PUSH sockets.</p> <h2>CONNECTION DIRECTION</h2>
<p>Note that in ZeroMQ, the connection direction and the direction of message flow can be entirely opposite. I.e. a client can connect to a server and send messages to it, or receive messages from it (depending on the direction of the socket types).</p> <h2>CONNECTION ATTRIBUTES</h2>
<p>Both Message::Passing::Input::ZeroMQ and Message::Passing::Output::ZeroMQ support either binding a server or connecting to a remote host, due to the fact that ZeroMQ connections can be in any direction, as noted above.</p>
<p>Therefore, each input or output should have one (but not both!) of the following attributes:</p> <h3>connect</h3>
<p>Connects to a remote server, e.g. &quot;tcp://192.168.0.1:5222&quot;</p> <h3>socket_bind</h3>
<p>Binds a server and waits for connections from clients, e.g. &quot;tcp://*:5222&quot;</p> <h3>socket_type</h3>
<p>This defaults to &quot;SUB&quot; for Message::Passing::Input::ZeroMQ and &quot;PUB&quot; for Message::Passing::Output::ZeroMQ, however you can override it to &quot;PUSH&quot;/&quot;PULL&quot; as appropriate for your use case if desired.</p> <h2>MORE COMPLEX EXAMPLES</h2>
<p>With this in mind, we can easily create a system which aggregates messages from multiple publishers, and passes them out (in a round-robin fashion) to a pool of workers.</p>

<pre>    # The message distributor:
    message-passing --input ZeroMQ --input_options '{&quot;socket_bind&quot;:&quot;tcp://*:5222&quot;}' \
        --output ZeroMQ --output_options '{&quot;socket_bind&quot;:&quot;tcp://*:5223&quot;,&quot;socket_type&quot;:&quot;PUSH&quot;}'
    # Workers
    {
        package MyApp::MessageWorker;
        use Moo;
        with 'Message::Passing::Role::Filter';
        sub filter {
            my ($self, $message) = @_;
            # .... process the message in any way you want here
            return undef; # Do not output the message..
        }
    }
    message-passing --input ZeroMQ --input_options '{&quot;connect&quot;:&quot;tcp://127.0.0.1:5223&quot;,&quot;socket_type&quot;:&quot;PULL&quot;}'
        --filter '+MyApp::MessageWorker'
        --output STDOUT
</pre>
<p>You log messages into the distributor as per the above simple example, and you can run multiple worker processes..</p>
<p>Less trivial setups could/would emit messages on error, or maybe re-emit the incoming message after transforming it in some way.</p> <h2>SEE ALSO</h2>
<p>For more detailed information about ZeroMQ and how it works, please consult the ZeroMQ guide and the other links below:</p>
<dl> 
<dt>Message::Passing::Output::ZeroMQ</dt> 
 
<dt>Message::Passing::Input::ZeroMQ</dt> 
 
<dt>Message::Passing</dt> 
 
<dt>ZMQ::FFI</dt> 
 
<dt>&lt;http://www.zeromq.org/&gt;</dt> 
 
<dt>&lt;http://zguide.zeromq.org/page:all&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Tomas (t0m) Doran &lt;bobtfish@bobtfish.net&gt;</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright Suretec Systems 2012.</p> <h2>LICENSE</h2>
<p>GNU Affero General Public License, Version 3</p>
<p>If you feel this is too restrictive to be able to use this software, please talk to us as we'd be willing to consider re-licensing under less restrictive terms.</p>
