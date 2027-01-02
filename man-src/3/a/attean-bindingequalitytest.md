---
title: "Attean::BindingEqualityTest(3)"
name: "attean-bindingequalitytest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-bindingequalitytest/"
description: "Attean::BindingEqualityTest – Test for equality of binding sets with bnode isomorphism"
---

<p>Attean::BindingEqualityTest – Test for equality of binding sets with bnode isomorphism</p> <h2>VERSION</h2>
<p>This document describes Attean::BindingEqualityTest version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $test      = Attean::BindingEqualityTest-&gt;new();
  if ($test-&gt;equals($iter_a, $iter_b)) {
    say "Iterators contain equivalent bindings";
  }</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;equals ( $graph1, $graph2 )&quot;</dt> 
<dd>Returns true if the invocant and $graph represent two equal RDF graphs (e.g. there exists a bijection between the RDF statements of the invocant and $graph).</dd> 
<dt>&quot;is_subgraph_of ( $graph1, $graph2 )&quot;</dt> 
<dd>Returns true if the invocant is a subgraph of $graph. (i.e. there exists an injection of RDF statements from the invocant to $graph.)</dd> 
<dt>&quot;injection_map ( $graph1, $graph2 )&quot;</dt> 
<dd>If the invocant is a subgraph of $graph, returns a mapping of blank node identifiers from the invocant graph to $graph as a hashref. Otherwise returns false. The solution is not always unique; where there exist multiple solutions, the solution returned is arbitrary.</dd> 
<dt>split_blank_statements( $iter )</dt> 
<dd>Returns two array refs containing bindings from $iter, with bindings containing blank nodes and bindings without any blank nodes, respectively.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
