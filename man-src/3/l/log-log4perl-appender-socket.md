---
title: "Log::Log4perl::Appender::Socket(3)"
name: "log-log4perl-appender-socket"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-appender-socket/"
description: "Log::Log4perl::Appender::Socket – Log to a socket"
---

<p>Log::Log4perl::Appender::Socket – Log to a socket</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Log4perl::Appender::Socket;
    my $appender = Log::Log4perl::Appender::Socket-&gt;new(
      PeerAddr =&gt; "server.foo.com",
      PeerPort =&gt; 1234,
    );
    $appender-&gt;log(message =&gt; "Log me\n");</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple appender for writing to a socket. It relies on IO::Socket::INET and offers all parameters this module offers.</p>
<p>Upon destruction of the object, pending messages will be flushed and the socket will be closed.</p>
<p>If the appender cannot contact the server during the initialization phase (while running the constructor &quot;new&quot;), it will &quot;die()&quot;.</p>
<p>If the appender fails to log a message because the socket's &quot;send()&quot; method fails (most likely because the server went down), it will try to reconnect once. If it succeeds, the message will be sent. If the reconnect fails, a warning is sent to STDERR and the &quot;log()&quot; method returns, discarding the message.</p>
<p>If the option &quot;silent_recovery&quot; is given to the constructor and set to a true value, the behaviour is different: If the socket connection can't be established at initialization time, a single warning is issued. Every log attempt will then try to establish the connection and discard the message silently if it fails. If you don't even want the warning, set the &quot;no_warning&quot; option to a true value.</p>
<p>Connecting at initialization time may not be the best option when running under Apache1 Apache2/prefork, because the parent process creates the socket and the connections are shared among the forked children--all the children writing to the same socket could intermingle messages. So instead of that, you can use &quot;defer_connection&quot; which will put off making the connection until the first log message is sent.</p> <h2>EXAMPLE</h2>
<p>Write a server quickly using the IO::Socket::INET module:</p>

<pre>    use IO::Socket::INET;
    my $sock = IO::Socket::INET-&gt;new(
        Listen    =&gt; 5,
        LocalAddr =&gt; 'localhost',
        LocalPort =&gt; 12345,
        Proto     =&gt; 'tcp');
    while(my $client = $sock-&gt;accept()) {
        print &quot;Client connected\n&quot;;
        while(&lt;$client&gt;) {
            print &quot;$_\n&quot;;
        }
    }
</pre>
<p>Start it and then run the following script as a client:</p>

<pre>    use Log::Log4perl qw(:easy);
    my $conf = q{
        log4perl.category                  = WARN, Socket
        log4perl.appender.Socket           = Log::Log4perl::Appender::Socket
        log4perl.appender.Socket.PeerAddr  = localhost
        log4perl.appender.Socket.PeerPort  = 12345
        log4perl.appender.Socket.layout    = SimpleLayout
    };
    Log::Log4perl-&gt;init(\$conf);
    sleep(2);
    for(1..10) {
        ERROR(&quot;Quack!&quot;);
        sleep(5);
    }
</pre> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
