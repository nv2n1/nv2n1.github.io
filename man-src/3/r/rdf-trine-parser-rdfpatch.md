---
title: "RDF::Trine::Parser::RDFPatch(3)"
name: "rdf-trine-parser-rdfpatch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-rdfpatch/"
description: "RDF::Trine::Parser::RDFPatch – RDF-Patch Parser"
---

<p>RDF::Trine::Parser::RDFPatch – RDF-Patch Parser</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser::RDFPatch version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser::RDFPatch;
 my $serializer = RDF::Trine::Parser::RDFPatch-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Parser::RDFPatch class provides an API for serializing RDF graphs to the RDF-Patch syntax.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( )&quot;</dt> 
<dd>Returns a new RDF-Patch Parser object.</dd> 
<dt>&quot;namespace_map&quot;</dt> 
<dd>Returns the RDF::Trine::NamespaceMap object used in parsing.</dd> 
<dt>&quot;parse ( $base_uri, $rdf, \&amp;handler )&quot;</dt> 
 
<dt>&quot;parse_file ( $base, $fh, \&amp;handler )&quot;</dt> 
 
<dt>&quot;handle_op ( $op, $handler, $lineno )&quot;</dt> 
<dd>Handles the RDF::Trine::Parser::RDFPatch::Op operation object. For 'A'dd operations, the $handler callback is called with the RDF statement. Otherwise an exception is thrown.</dd> 
<dt>&quot;parse_line ( $line, $base )&quot;</dt> 
<dd>Returns an operation object.</dd> 
<dt>&quot;new ( $op, @args )&quot;</dt> 
<dd>Returns a new RDF-Patch Parser operation object.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://afs.github.io/rdf-patch/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
