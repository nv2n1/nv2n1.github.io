---
title: "Message::Passing::Manual::Cookbook(3)"
name: "message-passing-manual-cookbook"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-manual-cookbook/"
description: "Message::Passing::Manual::Cookbook – Common recipies"
---

<p>Message::Passing::Manual::Cookbook – Common recipies</p> <h2>Aggregating logs</h2> <h3>Logging from an application.</h3>
<p>You can use Log::Dispatch, or any log system which will output into Log::Dispatch.</p>

<pre>    use Log::Dispatch;
    use Log::Dispatch::Message::Passing;
    use Message::Passing::Filter::Encoder::JSON;
    use Message::Passing::Output::ZeroMQ;
    my $log = Log::Dispatch-&gt;new;
    $log-&gt;add(Log::Dispatch::Message::Passing-&gt;new(
        name      =&gt; 'myapp_aggregate_log',
        min_level =&gt; 'debug',
        output    =&gt; Message::Passing::Filter::Encoder::JSON-&gt;new(
            output_to =&gt; Message::Passing::Output::ZeroMQ-&gt;new(
                connect =&gt; 'tcp://192.168.0.1:5558',
            ),
        ),
    ));
    $log-&gt;warn($_) for qw/ foo bar baz /;
</pre> <h3>Aggregating this log</h3>
<p>As simple as using the command line interface:</p>

<pre>    message-pass --input ZeroMQ --input_options '{&quot;socket_bind&quot;:&quot;tcp://192.168.0.1:5558&quot;}' \
        --output File --output_options '{&quot;filename&quot;:&quot;/tmp/mylog&quot;}'
</pre>
<p>And you've now got a multi-host log aggregation system for your application!</p> <h3>Doing it manually</h3>
<p>You don't have to do any of the above, if you don't want to - you can easily reuse the ZeroMQ output yourself:</p>

<pre>    my $log = Message::Passing::Output::ZeroMQ-&gt;new(
        connect =&gt; 'tcp://192.168.0.1:5558',
        linger  =&gt; 1,  # make sure message is sent (flushed) before thread dies
    );
    $log-&gt;consume(&quot;A log message&quot;);
</pre> <h3>A note about outputs</h3>
<p>ZeroMQ is the recommended <b>output</b> for sending messages from within your application. This is because ZeroMQ uses a different (POSIX) thread to send messages - meaning that it transports messages independently to whatever your perl code is doing.</p>
<p>This is <b>not</b> the case for other message outputs, and therefore they are unlikely to work well, or at all, unless your application is already asynchronous and using an AnyEvent supported event library.</p> <h3>A note about ZeroMQ</h3>
<p>By default Message::Passing::ZeroMQ will use PUB/SUB sockets for logging, with a finite 'high water mark'.</p>
<p>This means that if your application logs significantly more data than you can fit down the network, you <b>will drop logs</b>.</p>
<p>If your application needs to do this, you can either increase this high water mark, or disable it (so ZeroMQ will buffer an infinite number of messages at the sending client - potentially using infinite RAM).</p>
<p>The default setting is for the output to buffer up to 10000 messages on the output side, which should be enough to manage short term peaks, but is low enough to be reasonably safe in terms of memory consumption for buffering</p> <h2>Aggregating syslog</h2>
<p>Assuming that you've got a regular syslogd setup and working, then you probably want to keep that. Having <b>some of</b> the log files on individual hosts can be very useful. Also, we'd like to avoid the script being a privileged user (which would be needed to get the standard port).</p>
<p>Therefore, we'll run a syslog listener on a high port (5140), and get the regular syslogd to ship messages to it. The listener will then forward from each host to a central aggregate logger (which is setup as above).</p> <h3>On host collector</h3>
<pre>    message-pass --input Syslog --output ZeroMQ --output_options '{&quot;connect&quot;:&quot;tcp://192.168.0.1:5558&quot;}'
</pre> <h3>Configuring your syslogd</h3>
<p>This should be easy, here's an example of what to add to rsyslogd.conf to get the syslog resent.</p>

<pre>    *.* =192.168.0.1:5140
</pre> <h2>Aggregating everything</h2>
<p>If you have hosts with both applications and syslog that you want to aggregate, then you can easily do both at once. This also means that your apps ship logs to a local buffer process rather than directly across the network - which is more resilient to short network outages.</p> <h2>AUTHOR, COPYRIGHT &amp; LICENSE</h2>
<p>See Message::Passing.</p>
