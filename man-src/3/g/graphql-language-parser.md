---
title: "GraphQL::Language::Parser(3)"
name: "graphql-language-parser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-language-parser/"
description: "GraphQL::Language::Parser – GraphQL Pegex parser"
---

<p>GraphQL::Language::Parser – GraphQL Pegex parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Language::Parser qw(parse);
  my $parsed = parse(
    $source
  );</code></pre><h2>DESCRIPTION</h2>
<p>Provides both an outside-accessible point of entry into the GraphQL parser (see above), and a subclass of Pegex::Parser to parse a document into an AST usable by GraphQL.</p> <h2>METHODS</h2> <h3>parse</h3>
<pre>  parse($source, $noLocation);
</pre>
<p><b>NB</b> that unlike in &quot;Pegex::Parser&quot; this is a function, not an instance method. This achieves hiding of Pegex implementation details.</p> <h3>format_error</h3>
<p>Override of parent method. Returns a GraphQL::Error.</p>
