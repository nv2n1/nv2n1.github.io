---
title: "CQL::ProxNode(3)"
name: "cql-proxnode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-proxnode/"
description: "CQL::ProxNode – represents a PROX node in a CQL parse tree"
---

<p>CQL::ProxNode – represents a PROX node in a CQL parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::ProxNode;
    my $node = CQL::ProxNode-&gt;new( left =&gt; $left );
    $node-&gt;addSecondTerm( $right );</code></pre>  <h2><b>new()</b></h2>
<p>Creates a new, incomplete, proximity node with the specified left-hand side. No right-hand side is specified at this stage: that must be specified later, using the <b>addSecondSubterm()</b> method. (That may seem odd, but it's just easier to write the parser that way.)</p>
<p>Proximity parameters may be added at any time, before or after the right-hand-side sub-tree is added.</p>

<pre>    my $prox = CQL::ProxNode-&gt;new( $term );
</pre> <h3><b>addSecondTerm()</b></h3> <h3><b>addModifier()</b></h3> <h3><b>getModifiers()</b></h3> <h3><b>op()</b></h3> <h3><b>opXCQL()</b></h3>
