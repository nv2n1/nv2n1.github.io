---
title: "RDF::Trine::Pattern(3)"
name: "rdf-trine-pattern"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-pattern/"
description: "RDF::Trine::Pattern – Class for basic graph patterns"
---

<p>RDF::Trine::Pattern – Class for basic graph patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Pattern version 1.019</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( @triples )&quot;</dt> 
<dd>Returns a new BasicGraphPattern structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;triples&quot;</dt> 
<dd>Returns a list of triples belonging to this BGP.</dd> 
<dt>&quot;type&quot;</dt> 
 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression.</dd> 
<dt>&quot;definite_variables&quot;</dt> 
<dd>Returns a list of the variable names that will be bound after evaluating this algebra expression.</dd> 
<dt>&quot;clone&quot;</dt> 
 
<dt>&quot;bind_variables ( \%bound )&quot;</dt> 
<dd>Returns a new pattern with variables named in %bound replaced by their corresponding bound values.</dd> 
<dt>&quot;subsumes ( $statement )&quot;</dt> 
<dd>Returns true if the pattern will subsume the $statement when matched against a triple store.</dd> 
<dt>&quot;merge_patterns ( @patterns )&quot;</dt> 
<dd>Given an array of patterns, this will merge them into one.</dd> 
<dt>&quot;sort_for_join_variables&quot;</dt> 
<dd>Returns a new pattern object with the subpatterns of the referrant sorted based on heuristics that ensure firstly that patterns can be joined on the same variable and secondly on the usual selectivity (i.e. how quickly the engine can drill down to the answer) of triple patterns. Calls &quot;subgroup&quot;, &quot;sort_triples&quot; and &quot;merge_patterns&quot; in that order.</dd> 
<dt>&quot;subgroup&quot;</dt> 
<dd>Splits the pattern object up in an array of pattern objects where the same triple patterns occur. It will group on common variables, so that triple patterns can be joined together is in a group together. It will also group triples that have no connection to other triples in a group. It will then order the groups, first by number triples with common variables, then by number of literals, then by the total number of terms that are not variables.</dd> 
<dt>&quot;sort_triples&quot;</dt> 
<dd>Will sort the triple patterns based on heuristics that looks at how many variables the patterns have, and where they occur, see REFERENCES for details. Returns a new sorted pattern object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>REFERENCES</h2>
<p>The heuristics to order triple patterns in this module is strongly influenced by The ICS-FORTH Heuristics-based SPARQL Planner (HSP) &lt;http://www.ics.forth.gr/isl/index_main.php?l=e&amp;c=645&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p>
<p>Kjetil Kjernsmo &quot;&lt;kjetilk@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
