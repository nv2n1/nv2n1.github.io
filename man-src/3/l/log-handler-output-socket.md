---
title: "Log::Handler::Output::Socket(3)"
name: "log-handler-output-socket"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-socket/"
description: "Log::Handler::Output::Socket – Send messages to a socket."
---

<p>Log::Handler::Output::Socket – Send messages to a socket.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::Socket;
    my $sock = Log::Handler::Output::Socket-&gt;new(
        peeraddr    =&gt; "127.0.0.1",
        peerport    =&gt; 44444,
        proto       =&gt; "tcp",
        timeout     =&gt; 10
    );
    $sock-&gt;log(message =&gt; $message);</code></pre><h2>DESCRIPTION</h2>
<p>With this module it's possible to send messages over the network.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::Socket object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>peeraddr</b></dt> 
<dd>The address of the server.</dd> 
<dt><b>peerport</b></dt> 
<dd>The port to connect to.</dd> 
<dt><b>proto</b></dt> 
<dd>The protocol you wish to use. Default is TCP.</dd> 
<dt><b>timeout</b></dt> 
<dd>The timeout to send message. The default is 5 seconds.</dd> 
<dt><b>persistent</b> and <b>reconnect</b></dt> 
<dd>With this option you can enable or disable a persistent connection and re-connect if the connection was lost. <p>Both options are set to 1 on default.</p> </dd> 
<dt><b>dump</b></dt> 
<dd>Do you like to dump the message? If you enable this option then all messages will be dumped with &quot;Data::Dumper&quot;.</dd> 
<dt><b>dumper</b></dt> 
<dd>Do you want to use another dumper as &quot;Data::Dumper&quot;? You can do the following as example:  <pre>    use Convert::Bencode_XS;
        dumper =&gt; sub { Convert::Bencode_XS::bencode($_[0]) }
    # or maybe
    use JSON::PC;
        dumper =&gt; sub { JSON::PC::convert($_[0]) }
    </pre> </dd> 
<dt><b>connect</b></dt> 
<dd>This option is only useful if you want to pass your own arguments to &quot;IO::Socket::INET&quot; and don't want use &quot;peeraddr&quot; and &quot;peerhost&quot;. <p>Example:</p>  <pre>        connect =&gt; {
            PerrAddr  =&gt; &quot;127.0.0.1&quot;,
            PeerPort  =&gt; 44444,
            LocalPort =&gt; 44445
        }
    </pre> <p>This options are passed to &quot;IO::Socket::INET&quot;.</p> </dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to send a message over the socket.</p>
<p>Example:</p>

<pre>    $sock-&gt;log(&quot;message&quot;);
</pre> <h3><b>connect()</b></h3>
<p>Connect to the socket.</p> <h3><b>disconnect()</b></h3>
<p>Disconnect from socket.</p> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Params::Validate;
    IO::Socket::INET;
    Data::Dumper;
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
