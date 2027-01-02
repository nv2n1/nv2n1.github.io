---
title: "AtteanX::Parser::Turtle(3)"
name: "atteanx-parser-turtle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-turtle/"
description: "AtteanX::Parser::Turtle – Turtle RDF Parser"
---

<p>AtteanX::Parser::Turtle – Turtle RDF Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::Turtle version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser     = AtteanX::Parser::Turtle-&gt;new( handler =&gt; sub {...}, base =&gt; $base_iri );
 
 # Parse data from a file-handle and handle triples in the 'handler' callback
 $parser-&gt;parse_cb_from_io( $fh );
 
 # Parse the given byte-string, and return an iterator of triples
 my $iter = $parser-&gt;parse_iter_from_bytes('&lt;s&gt; &lt;p&gt; 1, 2, 3 .');
 while (my $triple = $iter-&gt;next) {
   print $triple-&gt;as_string;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser for the Turtle RDF format.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Parser, Attean::API::PushParser, &lt;Attean::API::AbbreviatingParser&gt;, and &lt;Attean::API::TripleParser&gt;.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;canonicalize&quot;</dt> 
<dd>A boolean indicating whether term values should be canonicalized during parsing.</dd> 
<dt>&quot;blank_nodes&quot;</dt> 
 
<dt>&quot;has_blank_nodes_map&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;has_namespaces&quot;</dt> 
<dd>Returns true if the parser has a namespace map, false otherwise.</dd> 
<dt>parse_cb_from_io( $fh )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_cb_from_bytes( $data )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the UTF-8 encoded byte string $data.</dd> 
<dt>&quot;parse_term_from_bytes ( $bytes )&quot;</dt> 
 
<dt>&quot;parse_node ( $bytes )&quot;</dt> 
<dd>Returns the Attean::API::Term object corresponding to the node whose N-Triples serialization is found at the beginning of $bytes.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
