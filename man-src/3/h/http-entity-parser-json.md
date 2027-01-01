---
title: "HTTP::Entity::Parser::JSON(3)"
name: "http-entity-parser-json"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-entity-parser-json/"
description: "HTTP::Entity::Parser::JSON – parser for application/json"
---

<p>HTTP::Entity::Parser::JSON – parser for application/json</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Entity::Parser;
    my $parser = HTTP::Entity::Parser-&gt;new;
    $parser-&gt;register('application/json','HTTP::Entity::Parser::JSON');</code></pre><h2>LICENSE</h2>
<p>Copyright (C) Masahiro Nagano.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Masahiro Nagano &lt;kazeburo@gmail.com&gt;</p>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
