---
title: "IO::Socket::UNIX(3)"
name: "io-socket-unix"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-socket-unix/"
description: "IO::Socket::UNIX – Object interface for AF_UNIX domain sockets"
---

<p>IO::Socket::UNIX – Object interface for AF_UNIX domain sockets</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Socket::UNIX;
    my $SOCK_PATH = "$ENV{HOME}/unix-domain-socket-test.sock";
    # Server:
    my $server = IO::Socket::UNIX-&gt;new(
        Type =&gt; SOCK_STREAM(),
        Local =&gt; $SOCK_PATH,
        Listen =&gt; 1,
    );
    my $count = 1;
    while (my $conn = $server-&gt;accept()) {
        $conn-&gt;print("Hello " . ($count++) . "\n");
    }
    # Client:
    my $client = IO::Socket::UNIX-&gt;new(
        Type =&gt; SOCK_STREAM(),
        Peer =&gt; $SOCK_PATH,
    );
    # Now read and write from $client</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Socket::UNIX&quot; provides an object interface to creating and using sockets in the AF_UNIX domain. It is built upon the IO::Socket interface and inherits all the methods defined by IO::Socket.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( [ARGS] )</dt> 
<dd>Creates an &quot;IO::Socket::UNIX&quot; object, which is a reference to a newly created symbol (see the Symbol package). &quot;new&quot; optionally takes arguments, these arguments are in key-value pairs. <p>In addition to the key-value pairs accepted by IO::Socket, &quot;IO::Socket::UNIX&quot; provides.</p>  <pre>    Type        Type of socket (eg SOCK_STREAM or SOCK_DGRAM)
    Local       Path to local fifo
    Peer        Path to peer fifo
    Listen      Queue size for listen
    </pre> <p>If the constructor is only passed a single argument, it is assumed to be a &quot;Peer&quot; specification.</p> <p>If the &quot;Listen&quot; argument is given, but false, the queue size will be set to 5.</p> <p>If the constructor fails it will return &quot;undef&quot; and set the $IO::Socket::errstr package variable to contain an error message.</p>  <pre>    $sock = IO::Socket::UNIX-&gt;new(...)
        or die &quot;Cannot create socket - $IO::Socket::errstr\n&quot;;
    </pre> <p>For legacy reasons the error message is also set into the global $@ variable, and you may still find older code which looks here instead.</p>  <pre>    $sock = IO::Socket::UNIX-&gt;new(...)
        or die &quot;Cannot create socket - $@\n&quot;;
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>hostpath()</b></dt> 
<dd>Returns the pathname to the fifo at the local end</dd> 
<dt><b>peerpath()</b></dt> 
<dd>Returns the pathanme to the fifo at the peer end</dd>
</dl> <h2>SEE ALSO</h2>
<p>Socket, IO::Socket</p> <h2>AUTHOR</h2>
<p>Graham Barr. Currently maintained by the Perl Porters. Please report all bugs at &lt;https://github.com/Perl/perl5/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-8 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
