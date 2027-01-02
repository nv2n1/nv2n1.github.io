---
title: "RDF::Trine::Iterator::Graph::Materialized(3)"
name: "rdf-trine-iterator-graph-materialized"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-graph-materialized/"
description: "RDF::Trine::Iterator::Graph::Materialized – Materialized graph class"
---

<p>RDF::Trine::Iterator::Graph::Materialized – Materialized graph class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::Graph::Materialized version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator;
 
 my $iterator = RDF::Trine::Iterator::Graph::Materialized-&gt;new( \@data );
 while (my $statement = $iterator-&gt;next) {
        # do something with $statement
 }
 my $iterator = RDF::Trine::Iterator::Graph-&gt;new( \&amp;code );
 my $miter = $iterator-&gt;materialize;
 while (my $statement = $miter-&gt;next) {
        # do something with $statement
 }
 $miter-&gt;reset; # start the iteration again
 while (my $statement = $miter-&gt;next) {
     # ...
 }</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Iterator::Graph class.</p>
<dl> 
<dt>&quot;new ( \@results, %args )&quot;</dt> 
<dd>Returns a new materialized graph interator. Results must be a reference to an array containing individual results.</dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Returns the iterator to its starting position.</dd> 
<dt>&quot;next&quot;</dt> 
<dd>Returns the next item in the iterator.</dd> 
<dt>&quot;length&quot;</dt> 
<dd>Returns the number of elements in the iterator.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
