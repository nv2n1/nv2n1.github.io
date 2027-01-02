---
title: "RDF::Closure(3)"
name: "rdf-closure"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-closure/"
description: "RDF::Closure – pure Perl RDF inferencing"
---

<p>RDF::Closure – pure Perl RDF inferencing</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Iterator qw[sgrep];
 use RDF::Closure qw[iri mk_filter FLT_NONRDF FLT_BORING];
 
 my $data = iri('http://bloggs.example.com/foaf.rdf');
 my $foaf = iri('http://xmlns.com/foaf/0.1/index.rdf');
 
 my $model = RDF::Trine::Model-&gt;temporary_model;
 my $p     = 'RDF::Trine::Parser';
 $p-&gt;parse_url_into_model($data-&gt;uri, $model, context =&gt; $data-&gt;uri);
 $p-&gt;parse_url_into_model($foaf-&gt;uri, $model, context =&gt; $foaf-&gt;uri);
 
 my $cl = RDF::Closure::Engine-&gt;new('rdfs', $model);
 $cl-&gt;closure;
 
 my $filter = mk_filter(FLT_NONRDF|FLT_BORING, [$foaf]);  
 my $output = &amp;sgrep($filter, $model-&gt;as_stream);
 
 print RDF::Trine::Serializer
   -&gt;new('RDFXML')
   -&gt;serialize_iterator_to_string($output);</code></pre><h2>DESCRIPTION</h2>
<p>This distribution is a pure Perl RDF inference engine designed as an add-in for RDF::Trine. It is largely a port of Ivan Herman's Python RDFClosure library, though there has been some restructuing, and there are a few extras thrown in.</p>
<p>Where one of the Perl modules has a direct equivalent in Ivan's library, this is noted in the POD.</p> <h3>Functions</h3>
<p>This package inherits from RDF::Trine and exports the same functions, plus:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;mk_filter($basic_filters, $ignore_contexts)&quot; <p>Creates a filter (coderef) suitable for use with &quot;sgrep&quot; from RDF::Trine::Iterator.</p> <p>$basic_filters is an integer which can be assembled by bitwise-OR-ing the constants &quot;FLT_NONRDF&quot; and &quot;FLT_BORING&quot;.</p> <p>$ignore_contexts is an arrayref of RDF::Trine::Node objects, each of which represents a context that should be filtered out.</p>  <pre>  use RDF::Trine::Iterator qw[sgrep];
  use RDF::Closure qw[iri mk_filter FLT_NONRDF FLT_BORING];
  
  my $foaf   = iri('http://xmlns.com/foaf/0.1/index.rdf');
  my $filter = mk_filter(FLT_NONRDF|FLT_BORING, [$foaf]);
  
  my $remaining = &amp;sgrep($filter, $model-&gt;as_stream);
  
  # $remaining is now an iterator which will return all triples
  # from $model except: those in the FOAF named graph, those which
  # are non-RDF (e.g. literal subject) and those which are boring.
    </pre> <p>Which triples are boring? Any triple of the form { ?x owl:sameAs ?x .}, { ?x owl:equivalentProperty ?x .}, { ?x owl:equivalentClass ?x .}, { ?x rdfs:subPropertyOf ?x .} or { ?x rdfs:subClassOf ?x .} is boring (i.e. where these statements have the same term in subject and object position). Any triple where the subject, predicate and object nodes are all in the RDF, RDFS, OWL or XSD namespaces is boring. Other triples are not boring.</p> </dd>
</dl>
<p>For convenience, &quot;RDF::Closure&quot; also exports variables called $RDF, $RDFS, $OWL and $XSD which are RDF::Trine::Namespace objects.</p> <h2>SEE ALSO</h2>
<p>RDF::Closure::Engine, RDF::Closure::Model, RDF::Trine::Parser::OwlFn.</p>
<p>RDF::Trine, RDF::Query.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p>
<p>&lt;http://www.ivan-herman.net/Misc/2008/owlrl/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under any of the following licences:</p>
<ul> <li>The Artistic License 1.0 &lt;http://www.perlfoundation.org/artistic_license_1_0&gt;.</li> <li>The GNU General Public License Version 1 &lt;http://www.gnu.org/licenses/old-licenses/gpl-1.0.txt&gt;, or (at your option) any later version.</li> <li>The W3C Software Notice and License &lt;http://www.w3.org/Consortium/Legal/2002/copyright-software-20021231&gt;.</li> <li>The Clarified Artistic License &lt;http://www.ncftp.com/ncftp/doc/LICENSE.txt&gt;.</li>
</ul> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
