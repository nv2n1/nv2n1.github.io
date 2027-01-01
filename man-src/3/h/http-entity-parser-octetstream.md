---
title: "HTTP::Entity::Parser::OctetStream(3)"
name: "http-entity-parser-octetstream"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-entity-parser-octetstream/"
description: "HTTP::Entity::Parser::OctetStream – parser for application/octet-stream"
---

<p>HTTP::Entity::Parser::OctetStream – parser for application/octet-stream</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Entity::Parser;
    
    my $parser = HTTP::Entity::Parser-&gt;new;
    my ($params, $uplaods) = $parser-&gt;parse($env); # [] , []</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser class for application/octet-stream and other. This is used as default parser.</p>
<p>OctetStream always returns empty list.</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
