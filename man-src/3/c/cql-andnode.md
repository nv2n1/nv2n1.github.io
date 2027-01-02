---
title: "CQL::AndNode(3)"
name: "cql-andnode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-andnode/"
description: "CQL::AndNode – represents an AND node in a CQL parse tree"
---

<p>CQL::AndNode – represents an AND node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::AndNode;
    my $node = CQL::AndNode-&gt;new( left =&gt; $left, right =&gt; $right );</code></pre><h2>DESCRIPTION</h2>
<p>CQL::AndNode inherits from CQL::BooleanNode, where you will find most of the functionality.</p>
