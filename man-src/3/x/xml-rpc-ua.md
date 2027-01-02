---
title: "XML::RPC::UA(3)"
name: "xml-rpc-ua"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-rpc-ua/"
description: "XML::RPC::UA – Base class for XML::RPC UserAgent"
---

<p>XML::RPC::UA – Base class for XML::RPC UserAgent</p> <h2>SYNOPSIS</h2>
<p>Generic usage</p><pre><code>    use XML::RPC::Fast;
    
    my $client = XML::RPC::Fast-&gt;new(
        $uri,
        ua =&gt; XML::RPC::UA::LWP-&gt;new(
            timeout =&gt; 10,
            ua =&gt; 'YourApp/0.01', # default User-Agent http-header
        ),
    );</code></pre><h2>METHODS</h2>
<p>The following methods should be implemented</p> <h3>async ()</h3>
<p>Should return true, if useragent is asyncronous, false otherwise</p> <h3>call ( $method, $uri, body =&gt; $body, headers =&gt; { http-headers }, cb =&gt; $cb-&gt;( $response ) );</h3>
<p>Should process HTTP-request to $uri, using $method, passing $headers and $body, receive response, and invoke $cb with HTTP::Response object</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008-2009 Mons Anderson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons@cpan.org&gt;&quot;</p>
