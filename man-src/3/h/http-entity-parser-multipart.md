---
title: "HTTP::Entity::Parser::MultiPart(3)"
name: "http-entity-parser-multipart"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-entity-parser-multipart/"
description: "HTTP::Entity::Parser::MultiPart – parser for multipart/form-data"
---

<p>HTTP::Entity::Parser::MultiPart – parser for multipart/form-data</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Entity::Parser;
    
    my $parser = HTTP::Entity::Parser-&gt;new;
    $parser-&gt;register('multipart/form-data','HTTP::Entity::Parser::MultiPart');</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser class for multipart/form-data.</p>
<p>MultiPart parser use HTTP::MultiPartParser.</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
