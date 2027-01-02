---
title: "XML::GRDDL::Transformation::RDF_EASE::Functional(3)"
name: "xml-grddl-transformation-rdf_ease-functional"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grddl-transformation-rdf_ease-functional/"
description: "XML::GRDDL::Transformation::RDF_EASE::Functional – stand-alone RDF-EASE module"
---

<p>XML::GRDDL::Transformation::RDF_EASE::Functional – stand-alone RDF-EASE module</p> <h2>DESCRIPTION</h2>
<p>This module exports one function:</p>
<dl> 
<dt>&quot;rdfease_to_rdfa( $css, $xhtml, $as_dom )&quot;</dt> 
<dd>Takes an RDF-EASE (CSS) transformation and an XHTML document (well-formed string) and returns the resulting XHTML+RDFa document, which can then be fed to RDF::RDFa::Parser. <p>If $as_dom is true, returns an XML::LibXML::Document; otherwise, a string.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::GRDDL, XML::GRDDL::Transformation::RDF_EASE.</p>
<p>RDF::RDFa::Parser.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
