---
title: "GraphQL::Language::Grammar(3)"
name: "graphql-language-grammar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-language-grammar/"
description: "GraphQL::Language::Grammar – GraphQL grammar"
---

<p>GraphQL::Language::Grammar – GraphQL grammar</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pegex::Parser;
  use GraphQL::Language::Grammar;
  use Pegex::Tree::Wrap;
  use Pegex::Input;
  my $parser = Pegex::Parser-&gt;new(
    grammar =&gt; GraphQL::Language::Grammar-&gt;new,
    receiver =&gt; Pegex::Tree::Wrap-&gt;new,
  );
  my $text = 'query q { foo(name: "hi") { id } }';
  my $input = Pegex::Input-&gt;new(string =&gt; $text);
  my $got = $parser-&gt;parse($input);</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Pegex::Grammar, with the GraphQL grammar.</p> <h2>METHODS</h2> <h3>make_tree</h3>
<p>Override method from Pegex::Grammar.</p>
