---
title: "CQL::PrefixNode(3)"
name: "cql-prefixnode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-prefixnode/"
description: "CQL::PrefixNode – represents a prefix node in a CQL parse tree"
---

<p>CQL::PrefixNode – represents a prefix node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::PrefixNode;
    my $prefix = CQL::PrefixNode-&gt;new(
        name        =&gt; '',
        identifier  =&gt; '',
        subtree     =&gt; $node
    );</code></pre> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Creates a new CQL::PrefixNode inducing a mapping from the specified qualifier-set name to the specified identifier across the specified subtree.</p> <h3><b>getPrefix()</b></h3> <h3><b>getSubtree()</b></h3> <h3><b>toCQL()</b></h3> <h3><b>toXCQL()</b></h3>
