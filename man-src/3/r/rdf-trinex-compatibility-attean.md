---
title: "RDF::TrineX::Compatibility::Attean(3)"
name: "rdf-trinex-compatibility-attean"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trinex-compatibility-attean/"
description: "RDF::TrineX::Compatibility::Attean – Compatibility layer between Attean and RDF::Trine"
---

<p>RDF::TrineX::Compatibility::Attean – Compatibility layer between Attean and RDF::Trine</p> <h2>SYNOPSIS</h2>
<p>In modules that have new Attean methods, but otherwise uses RDF::Trine, just go:</p><pre><code>  use RDF::TrineX::Compatibility::Attean;</code></pre><h2>DESCRIPTION</h2>
<p>For now, only certain methods of Attean classes are supported. They are added to the respective RDF::Trine classes by this module. They are:</p>
<ul> <li>&quot;RDF::Trine::Node::equals&quot;</li> <li>&quot;RDF::Trine::Node::ntriples_string&quot;</li> <li>&quot;RDF::Trine::Node::Resource::abs&quot;</li> <li>&quot;RDF::Trine::Node::Literal::value&quot;</li> <li>&quot;RDF::Trine::Node::Literal::language&quot;</li> <li>&quot;RDF::Trine::Node::Literal::datatype&quot;</li> <li>&quot;RDF::Trine::Model::get_quads&quot;</li> <li>&quot;RDF::Trine::Model::count_quads&quot;</li>
</ul> <h2>TODO</h2>
<p>I'm unsure on how &quot;RDF::Trine::Node::Literal::has_datatype&quot; should be treated. Attean implements RDF 1.1, where all literals have a datatype, so to Attean, &quot;has_datatype&quot; would always be true, but that would be surprising to Trine users. For now, I have chosen to solve this only at the output level, i.e. the &quot;RDF::Trine::Node::Literal::datatype&quot; will return the RDF 1.1 datatypes, but &quot;has_datatype&quot; is still false for what was in RDF 1.0 plain literals and language literals.</p> <h2>BUGS</h2>
<p>One should be that this module is a hack to make legacy code run while being in transition to Attean. It was initially motivated by making RDF::RDFa::Generator run on both frameworks. It may do surprising things.</p>
<p>Nevertheless, please report any bugs or things you miss from Attean here: &lt;https://github.com/kjetilk/p5-rdf-trinex-compatibility-attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2017 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
