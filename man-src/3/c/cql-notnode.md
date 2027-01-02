---
title: "CQL::NotNode(3)"
name: "cql-notnode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-notnode/"
description: "CQL::NotNode – represents a NOT node in a CQL parse tree"
---

<p>CQL::NotNode – represents a NOT node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::NotNode;
    my $node = CQL::NotNode-&gt;new( left =&gt; $left, right =&gt; $right );</code></pre><h2>DESCRIPTION</h2>
<p>CQL::NotNode inherits from CQL::BooleanNode, where you'll find most of the functionality.</p>
