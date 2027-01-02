---
title: "AtteanX::Parser::RDFXML(3)"
name: "atteanx-parser-rdfxml"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-rdfxml/"
description: "AtteanX::Parser::RDFXML – RDF/XML Parser"
---

<p>AtteanX::Parser::RDFXML – RDF/XML Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::RDFXML version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser = Attean-&gt;get_parser('RDFXML')-&gt;new(base =&gt; $base_iri);
 use AtteanX::Parser::Turtle;
 my $parser     = AtteanX::Parser::Turtle-&gt;new( handler =&gt; sub {...}, base =&gt; $base_iri );
 
 # Parse data from a file-handle and handle triples in the 'handler' callback
 $parser-&gt;parse_cb_from_io( $fh );
 
 # Parse the given byte-string, and return an iterator of triples
 my $iter = $parser-&gt;parse_iter_from_bytes('&lt;rdf:RDF&gt;...&lt;/rdf:RDF&gt;');
 while (my $triple = $iter-&gt;next) {
   print $triple-&gt;as_string;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser for the RDF/XML format.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Parser, Attean::API::PushParser, &lt;Attean::API::AbbreviatingParser&gt;, and &lt;Attean::API::TripleParser&gt;.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;bnode_prefix&quot;</dt> 
 
<dt>&quot;blank_nodes&quot;</dt> 
<dd>A string prefix for identifiers generated for blank nodes.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
<dd>Returns the canonical media type for SPARQL XML: application/sparql-results+json.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types that may be parsed with the SPARQL XML parser: application/sparql-results+json.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions that may be parsed with the parser.</dd> 
<dt>parse_cb_from_io( $fh )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_cb_from_bytes( $data )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the UTF-8 encoded byte string $data.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
