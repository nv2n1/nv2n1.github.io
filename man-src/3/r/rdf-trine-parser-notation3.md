---
title: "RDF::Trine::Parser::Notation3(3)"
name: "rdf-trine-parser-notation3"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-notation3/"
description: "RDF::Trine::Parser::Notation3 – Notation 3 Parser"
---

<p>RDF::Trine::Parser::Notation3 – Notation 3 Parser</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 my $parser     = RDF::Trine::Parser-&gt;new( 'Notation3' );
 $parser-&gt;parse_into_model( $base_uri, $data, $model );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Notation 3 parser for RDF::Trine.</p> <h3>Methods</h3>
<p>This package exposes the standard RDF::Trine::Parser methods, plus:</p>
<dl> 
<dt>forAll($handler)</dt> 
<dd>Sets a callback handler for @forAll directives found in the top-level graph. (@forAll found in nested formulae will not be passed to this callback.) <p>The handler should be a coderef that takes a single argument: an RDF::Trine::Node::Resource.</p> <p>If you do not set a handler, a warning will be issued when this directive are encountered in the top level graph, but parsing will continue.</p> </dd> 
<dt>forSome($handler)</dt> 
<dd>As &quot;forAll&quot; but handles @forSome directives.</dd> 
<dt>&quot;parse_formula($base, $input)&quot;</dt> 
<dd>Returns an RDF::Trine::Node::Formula object representing the Notation 3 formula given as $input. $input should not include the &quot;{&quot;...&quot;}&quot; wrappers.</dd>
</dl> <h3>Datatype Callbacks</h3>
<p>The constructor accepts a hashref of callbacks associated with datatypes, which will be triggered after a literal has been parsed with that datatype. Let's imagine that you want to replace all xsd:integer literals with URIs like &quot;http:;//example.net/numbers/123&quot;...</p>

<pre> my $parser = RDF::Trine::Parser::Notation3-&gt;new(
   datatype_callback =&gt; {
     'http://www.w3.org/2001/XMLSchema#integer' =&gt; sub {
       my ($lit, $tr_hnd) = @_;
       return RDF::Trine::Node::Resource-&gt;new(
         'http:;//example.net/numbers/' . $lit-&gt;literal_value
       );
     },
   },
 );
</pre>
<p>Note the second argument passed to the callback $tr_hnd. We don't use it here, but it's a coderef that can be called with RDF::Trine::Statement objects to add additional triples to the graph being parsed.</p>
<p>This facility, combined with shortcuts from RDF::Trine::Parser::ShorthandRDF is pretty useful for creating domain-specific languages.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TriN3&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Parser::NTriples, RDF::Trine::Parser::Turtle, RDF::Trine::Parser::ShorthandRDF.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &quot;&lt;tobyink@cpan.org&gt;&quot;</p>
<p>Based on RDF::Trine::Parser::Turtle by Gregory Todd Williams.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (c) 2006-2010 Gregory Todd Williams.</p>
<p>Copyright (c) 2010-2012 Toby Inkster.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
