---
title: "RDF::Trine::Parser::RDFXML(3)"
name: "rdf-trine-parser-rdfxml"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-rdfxml/"
description: "RDF::Trine::Parser::RDFXML – RDF/XML Parser"
---

<p>RDF::Trine::Parser::RDFXML – RDF/XML Parser</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser::RDFXML version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 my $parser     = RDF::Trine::Parser-&gt;new( 'rdfxml' );
 $parser-&gt;parse_into_model( $base_uri, $data, $model );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Parser class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>&quot;parse_into_model ( $base_uri, $data, $model [, context =&gt; $context] )&quot;</dt> 
<dd>Parses the bytes in $data, using the given $base_uri. For each RDF statement parsed, will call &quot;$model-&gt;add_statement( $statement )&quot;.</dd> 
<dt>&quot;parse ( $base_uri, $rdf, \&amp;handler )&quot;</dt> 
 
<dt>&quot;parse_file ( $base_uri, $fh, \&amp;handler )&quot;</dt> 
<dd>Parses all data read from the filehandle $fh, using the given $base_uri. For each RDF statement parsed, $handler-&gt;( $st ) is called. <p>Note: The filehandle should NOT be opened with the &quot;:encoding(UTF-8)&quot; IO layer, as this is known to cause problems for XML::SAX.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/rdf-syntax-grammar/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
