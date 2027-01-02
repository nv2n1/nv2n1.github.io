---
title: "RDF::TriN3(3)"
name: "rdf-trin3"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trin3/"
description: "RDF::TriN3 – notation 3 extensions for RDF::Trine"
---

<p>RDF::TriN3 – notation 3 extensions for RDF::Trine</p> <h2>DESCRIPTION</h2>
<p>This module extends RDF::Trine in three ways:</p>
<ul> <li>Adds a Notation 3 parser.</li> <li>Adds a Notation 3 serializer.</li> <li>Provides a subclass of literals to represent Notation 3 formulae.</li>
</ul>
<p>In addition, a parser is provided for Notation 3 extended with ShorthandRDF notation - &lt;http://esw.w3.org/ShorthandRDF&gt;.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Implementing N3 logic and the cwm built-ins is considered outside the scope of this distribution, though I am interested in doing that as part of a separate project.</p>
<p>RDF::TriN3 currently relies entirely on RDF::Trine to provide implementations of the concept of graphs, and storage. Thus any graphs that can't be represented using RDF::Trine can't be represented in RDF::TriN3. RDF::Trine's graph model is a superset of RDF, but a subset of Notation 3's model. While this allows literal subjects, and literal and blank node predicates, these may not be supported by all storage engines; additionally top-level variables (?foo), and top-level @forSome and @forAll (i.e. not nested inside a formula) might cause problems.</p>
<p>RDF::Trine::Store::DBI has some issues with literal subjects, and literal and blank node predicates, allowing them to be stored, but not retrieved. From version 0.128, RDF::Trine::Store::DBI offers a &quot;clear_restrictions&quot; method that should resolve these issues. RDF::Trine::Store::Memory is fine. Other stores are not tested.</p>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Node::Formula, RDF::Trine::Parser::Notation3, RDF::Trine::Serializer::Notation3.</p>
<p>RDF::Trine::Parser::ShorthandRDF, RDF::Trine::Parser::Pretdsl.</p>
<p>RDF::Trine.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p>
<p>&lt;http://www.w3.org/DesignIssues/Notation3&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2010-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
