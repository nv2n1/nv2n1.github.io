---
title: "FCGI::Client(3)"
name: "fcgi-client"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-client/"
description: "FCGI::Client – client library for fastcgi protocol"
---

<p>FCGI::Client – client library for fastcgi protocol</p> <h2>SYNOPSIS</h2>
<pre><code>    use FCGI::Client;
    my $sock = IO::Socket::INET-&gt;new(
        PeerAddr =&gt; '127.0.0.1',
        PeerPort =&gt; $port,
    ) or die $!;
    my $client = FCGI::Client::Connection-&gt;new( sock =&gt; $sock );
    my ( $stdout, $stderr ) = $client-&gt;request(
        +{
            REQUEST_METHOD =&gt; 'GET',
            QUERY_STRING   =&gt; 'foo=bar',
        },
        ''
    );</code></pre><h2>DESCRIPTION</h2>
<p>FCGI::Client is client library for fastcgi protocol.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom @*(#RJKLFHFSDLJF gmail.com&gt;</p> <h2>THANKS TO</h2>
<p>peterkeen</p> <h2>SEE ALSO</h2>
<p>FCGI, &lt;http://www.fastcgi.com/drupal/node/6?q=node/22&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
