---
title: "RDF::Trine::Parser::Turtle(3)"
name: "rdf-trine-parser-turtle"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-turtle/"
description: "RDF::Trine::Parser::Turtle – Turtle RDF Parser"
---

<p>RDF::Trine::Parser::Turtle – Turtle RDF Parser</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser::Turtle version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 my $parser     = RDF::Trine::Parser-&gt;new( 'turtle' );
 $parser-&gt;parse_into_model( $base_uri, $data, $model );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser for the Turtle RDF format.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Parser class.</p>
<dl> 
<dt>&quot;new ( [ namespaces =&gt; $map ] )&quot;</dt> 
<dd>Returns a new Turtle parser.</dd> 
<dt>&quot;parse ( $base_uri, $rdf, \&amp;handler )&quot;</dt> 
<dd>Parses the bytes in $data, using the given $base_uri. Calls the &quot;triple&quot; method for each RDF triple parsed. This method does nothing by default, but can be set by using one of the default &quot;parse_*&quot; methods.</dd> 
<dt>&quot;parse_file ( $base_uri, $fh, $handler )&quot;</dt> 
<dd>Parses all data read from the filehandle or file $fh, using the given $base_uri. If $fh is a filename, this method can guess the associated parse. For each RDF statement parses $handler is called.</dd> 
<dt>&quot;parse_node ( $string, $base, [ token =&gt; \$token ] )&quot;</dt> 
<dd>Returns the RDF::Trine::Node object corresponding to the node whose N-Triples serialization is found at the beginning of $string. If a reference to $token is given, it is dereferenced and set to the RDF::Trine::Parser::Turtle::Token tokenizer object, allowing access to information such as the token's position in the input string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
