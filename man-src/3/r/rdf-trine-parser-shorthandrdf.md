---
title: "RDF::Trine::Parser::ShorthandRDF(3)"
name: "rdf-trine-parser-shorthandrdf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-shorthandrdf/"
description: "RDF::Trine::Parser::ShorthandRDF – Shorthand RDF Parser"
---

<p>RDF::Trine::Parser::ShorthandRDF – Shorthand RDF Parser</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 my $parser     = RDF::Trine::Parser-&gt;new( 'ShorthandRDF' );
 $parser-&gt;parse_into_model( $base_uri, $data, $model );</code></pre><h2>DESCRIPTION</h2>
<p>ShorthandRDF is an extension of N3 syntax. It's currently defined at &lt;http://esw.w3.org/ShorthandRDF&gt;.</p> <h3>Methods</h3>
<p>This package exposes the same methods as RDF::Trine::Parser::Notation3.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TriN3&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::TriN3, RDF::Trine::Parser::Pretdsl, RDF::Trine::Parser::Notation3.</p>
<p>&lt;http://esw.w3.org/ShorthandRDF&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &quot;&lt;tobyink@cpan.org&gt;&quot;</p>
<p>Based on RDF::Trine::Parser::Turtle by Gregory Todd Williams.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2006-2010 Gregory Todd Williams.</p>
<p>Copyright (c) 2010-2012 Toby Inkster.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
