---
title: "RDF::Trine::Serializer::NTriples::Canonical(3)"
name: "rdf-trine-serializer-ntriples-canonical"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-ntriples-canonical/"
description: "RDF::Trine::Serializer::NTriples::Canonical – Canonical representation of an RDF model"
---

<p>RDF::Trine::Serializer::NTriples::Canonical – Canonical representation of an RDF model</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Serializer::NTriples::Canonical version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine::Serializer::NTriples::Canonical;
  my $serializer = RDF::Trine::Serializer::NTriples-&gt;new( onfail=&gt;'truncate' );
  $serializer-&gt;serialize_model_to_file(FH, $model);</code></pre><h2>DESCRIPTION</h2>
<p>This module produces a canonical string representation of an RDF graph. If the graph contains blank nodes, sometimes there is no canonical representation that can be produced. The 'onfail' option allows you to decide what is done in those circumstances:</p>
<ul> <li>truncate - drop problematic triples and only serialize a subgraph.</li> <li>append - append problematic triples to the end of graph. The result will be non-canonical. This is the default behaviour.</li> <li>space - As with 'append', but leave a blank line separating the canonical and non-canonical portions of the graph.</li> <li>die - cause a fatal error.</li>
</ul>
<p>Other than the 'onfail' option, this package has exactly the same interface as RDF::Trine::Serializer::NTriples, providing &quot;serialize_model_to_file&quot; and &quot;serialize_model_to_string&quot; methods.</p>
<p>This package will be considerably slower than the non-canonicalising serializer though, so should only be used for small to medium-sized graphs, and only when you need canonicalisation (e.g. for side-by-side comparison of two graphs to check they're isomorphic; or creating a canonical representation for digital signing).</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Serializer::NTriples class.</p>
<dl> 
<dt>&quot;new ( [ onfail =&gt; $rule ] )&quot;</dt> 
<dd>Returns a new Canonical N-Triples serializer object. If specified, the value of the 'onfail' argument dictates the handling of blank nodes with no canonical representation. The allowable rule values are 'truncate', 'append', 'space', and 'die', and their respective behaviour is described in &quot;DESCRIPTION&quot; above.</dd> 
<dt>&quot;serialize_model_to_file ( $fh, $model )&quot;</dt> 
<dd>Serializes the $model to canonical NTriples, printing the results to the supplied filehandle &quot;&lt;$fh&quot;&gt;.</dd> 
<dt>&quot;serialize_model_to_string ( $model )&quot;</dt> 
<dd>Serializes the $model to canonical NTriples, returning the result as a string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p><i>Signing RDF Graphs</i>, Jeremey J Carroll, Digital Media Systems Laboratory, HB Laboratories Bristol. HPL-2003-142, 23 July 2003. &lt;http://www.hpl.hp.com/techreports/2003/HPL-2003-142.pdf&gt;.</p>
<p>RDF::Trine, RDF::Trine::Serializer::NTriples.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2010 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.1 or, at your option, any later version of Perl 5 you may have available.</p>
