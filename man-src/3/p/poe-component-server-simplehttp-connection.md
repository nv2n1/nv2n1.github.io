---
title: "POE::Component::Server::SimpleHTTP::Connection(3)"
name: "poe-component-server-simplehttp-connection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-simplehttp-connection/"
description: "POE::Component::Server::SimpleHTTP::Connection – Stores connection information for SimpleHTTP"
---

<p>POE::Component::Server::SimpleHTTP::Connection – Stores connection information for SimpleHTTP</p> <h2>VERSION</h2>
<p>version 2.30</p> <h2>SYNOPSIS</h2>
<pre><code>        use POE::Component::Server::SimpleHTTP::Connection;
        my $connection = POE::Component::Server::SimpleHTTP::Connection-&gt;new( $socket );
        # Print some stuff
        print $connection-&gt;remote_port;</code></pre><h2>DESCRIPTION</h2>
<pre>        This module simply holds some information from a SimpleHTTP connection.
</pre> <h3>METHODS</h3>
<pre>        my $connection = POE::Component::Server::SimpleHTTP::Connection-&gt;new( $socket );
        $connection-&gt;remote_ip();       # Returns remote address as a string ( 1.1.1.1 or 2000::1 )
        $connection-&gt;remote_port();     # Returns remote port
        $connection-&gt;remote_addr();     # Returns true remote address, consult the L&lt;Socket&gt; POD
        $connection-&gt;local_addr();      # Returns true local address, same as above
        $connection-&gt;local_ip();        # Returns remote address as a string ( 1.1.1.1 or 2000::1 )
        $connection-&gt;local_port();      # Returns local port
        $connection-&gt;dead();            # Returns a boolean value whether the socket is closed or not
        $connection-&gt;ssl();             # Returns a boolean value whether the socket is SSLified or not
        $connection-&gt;sslcipher();       # Returns the SSL Cipher type or undef if not SSL
        $connection-&gt;ID();          # unique ID of this connection
</pre> <h3>EXPORT</h3>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>POE::Component::Server::SimpleHTTP, POE::Component::Server::SimpleHTTP::Response</p> <h2>AUTHOR</h2>
<p>Apocalypse &lt;APOCAL@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Apocalypse, Chris Williams, Eriam Schaffter, Marlon Bailey and Philip Gwyn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
