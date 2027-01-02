---
title: "RDF::Trine::Parser::OwlFn::Grammar(3)"
name: "rdf-trine-parser-owlfn-grammar"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-owlfn-grammar/"
description: "RDF::Trine::Parser::OwlFn::Grammar – provides a Parse::RecDescent grammar for OWL 2.0 Functional Syntax"
---

<p>RDF::Trine::Parser::OwlFn::Grammar – provides a Parse::RecDescent grammar for OWL 2.0 Functional Syntax</p> <h2>DESCRIPTION</h2>
<p>This package provides two methods:</p>
<ul> <li>&quot;grammar&quot; <p>Returns the grammar as a string.</p> </li> <li>&quot;new&quot; <p>Returns a Parse::RecDescent parser object using the grammar</p> </li>
</ul>
<p>Additionally, if you run this &quot;Grammar.pm&quot; module directly at the command line:</p>

<pre>  perl -w Grammar.pm
</pre>
<p>It will generate a file called &quot;Compiled.pm&quot; containing a pre-compiled Parse::RecDescent parser.</p> <h2>CONFORMANCE</h2>
<p>This grammar deviates from the official one in a few places:</p>
<ul> <li>QName (a.k.a. CURIE) syntax is slightly broken - in most cases you won't notice it.</li> <li>CSS-style comments (/* ... */) are allowed.</li> <li>Unquoted xsd:nonNegativeInteger tokens can be used as literals.</li> <li>The unquoted tokens 'true' and 'false' can be used as literals.</li> <li>Multiple &quot;Ontology(...)&quot; instances are allowed in a single file.</li>
</ul> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/2009/REC-owl2-syntax-20091027/#Appendix:_Complete_Grammar_.28Normative.29&gt;, &lt;http://www.w3.org/TR/2009/REC-owl2-mapping-to-rdf-20091027/#Mapping_from_the_Structural_Specification_to_RDF_Graphs&gt;.</p>
<p>RDF::Trine::Parser::OwlFn.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
