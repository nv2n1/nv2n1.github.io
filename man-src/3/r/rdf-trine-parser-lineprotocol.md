---
title: "RDF::Trine::Parser::LineProtocol(3)"
name: "rdf-trine-parser-lineprotocol"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-lineprotocol/"
description: "RDF::Trine::Parser::LineProtocol – RDF LineProtocol Parser"
---

<p>RDF::Trine::Parser::LineProtocol – RDF LineProtocol Parser</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser::LineProtocol version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser::LineProtocol;
 my $serializer = RDF::Trine::Parser::LineProtocol-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>The RDF::Trine::Parser::LineProtocol class provides A line-based protocol for querying and updating triple/quad stores.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;handle_op ( $op, $handler, $lineno )&quot;</dt> 
<dd>Handles the RDF::Trine::Parser::RDFPatch::Op operation object. For 'A'dd operations, the $handler callback is called with the RDF statement. Otherwise an exception is thrown.</dd> 
<dt>&quot;parse_line ( $line, $base )&quot;</dt> 
<dd>Parses the Line Protocol string $line and returns the corresponding RDF::Trine::Parser::RDFPatch::Op object.</dd> 
<dt>&quot;execute_line ( $line, $model, $out )&quot;</dt> 
<dd>Parses the Line Protocol string $line and executes the parsed operation using the supplied $model. If the operation returns results (in the case of a Query operation), they are printed to the $out file handle.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://afs.github.io/rdf-patch/&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
