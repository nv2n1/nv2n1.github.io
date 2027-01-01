---
title: "HTTP::Entity::Parser::UrlEncoded(3)"
name: "http-entity-parser-urlencoded"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-entity-parser-urlencoded/"
description: "HTTP::Entity::Parser::UrlEncoded – parser for application/x-www-form-urlencoded"
---

<p>HTTP::Entity::Parser::UrlEncoded – parser for application/x-www-form-urlencoded</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Entity::Parser;
    
    my $parser = HTTP::Entity::Parser-&gt;new;
    $parser-&gt;register('application/x-www-form-urlencoded','HTTP::Entity::Parser::UrlEncoded');</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser class for application/x-www-form-urlencoded.</p> <h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
