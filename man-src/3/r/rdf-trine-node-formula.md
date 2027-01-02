---
title: "RDF::Trine::Node::Formula(3)"
name: "rdf-trine-node-formula"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-node-formula/"
description: "RDF::Trine::Node::Formula – RDF Node class for formulae / graph literals"
---

<p>RDF::Trine::Node::Formula – RDF Node class for formulae / graph literals</p> <h2>DESCRIPTION</h2>
<p>Formulae are implemented as a subclass of literals. Parts of Trine that have no special knowledge about formulae (e.g. the Turtle serialiser) will just see them as literals with a particular datatype URI (http://open.vocab.org/terms/Formula).</p>
<p>If your code needs to detect formulae nodes, try:</p>

<pre>  use Scalar::Util qw[blessed];
  if (blessed($node) &amp;&amp; $node-&gt;isa('RDF::Trine::Node::Formula'))
    { ... do stuff to formulae ... }
</pre>
<p>or perhaps</p>

<pre>  use Scalar::Util qw[blessed];
  if (blessed($node) &amp;&amp; $node-&gt;can('pattern'))
    { ... do stuff to formulae ... }
</pre> <h2>Constructor</h2>
<dl> 
<dt>&quot;new ( $pattern )&quot;</dt> 
<dd>Returns a new Formula structure. This is a subclass of RDF::Trine::Node::Literal. <p>$pattern is an RDF::Trine::Pattern or a string capable of being parsed with RDF::Trine::Parser::Notation3-&gt;parse_formula.</p> </dd>
</dl> <h2>Methods</h2>
<dl> 
<dt>&quot;pattern ( $node )&quot;</dt> 
<dd>Returns the formula as an RDF::Trine::Pattern.</dd> 
<dt>&quot;forAll&quot;</dt> 
<dd>Returns the a list of nodes with the @forAll quantifier. <p>This is a fairly obscure bit of N3 semantics.</p> </dd> 
<dt>&quot;forSome&quot;</dt> 
<dd>Returns the a list of nodes with the @forSome quantifier. <p>This is a fairly obscure bit of N3 semantics.</p> </dd> 
<dt>&quot;as_literal_notation&quot;</dt> 
<dd>Returns the formula in Notation-3-like syntax, excluding the wrapping &quot;{&quot;...&quot;}&quot;. <p>Uses absolute URIs whenever possible, avoiding relative URI references, QNames and keywords.</p> </dd> 
<dt>&quot;from_literal_notation ( $string, $base )&quot;</dt> 
<dd>Modifies the formula's value using Notation 3 syntax, excluding the wrapping &quot;{&quot;...&quot;}&quot;.</dd> 
<dt>&quot;equal ( $node )&quot;</dt> 
<dd>Returns true if the two nodes are equal, false otherwise. <p>TODO - really need a &quot;not equal, but equivalent&quot; method.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TriN3&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Node, RDF::Trine::Pattern.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &quot;&lt;tobyink@cpan.org&gt;&quot;</p>
<p>Based on RDF::Trine::Node::Literal by Gregory Todd Williams.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2006-2010 Gregory Todd Williams.</p>
<p>Copyright (c) 2010-2012 Toby Inkster.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
