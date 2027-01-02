---
title: "GraphQL::Language::Receiver(3)"
name: "graphql-language-receiver"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-language-receiver/"
description: "GraphQL::Language::Receiver – GraphQL Pegex AST constructor"
---

<p>GraphQL::Language::Receiver – GraphQL Pegex AST constructor</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  # this class used internally by:
  use GraphQL::Language::Parser qw(parse);
  my $parsed = parse($source);</code></pre><h2>DESCRIPTION</h2>
<p>Subclass of Pegex::Receiver to turn Pegex parsing events into data usable by GraphQL.</p>
