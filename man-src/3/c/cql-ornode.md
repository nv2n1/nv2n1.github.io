---
title: "CQL::OrNode(3)"
name: "cql-ornode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-ornode/"
description: "CQL::OrNode – represents an OR node in a CQL parse tree"
---

<p>CQL::OrNode – represents an OR node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::OrNode;
    my $node = CQL::OrNode-&gt;new( left =&gt; $left, right =&gt; $right );</code></pre><h2>DESCRIPTION</h2>
<p>CQL::OrNode inherits from CQL::BooleanNode, where you'll find most of the functionality.</p>
