---
title: "RDF::RDFa::Parser::OpenDocumentObjectModel(3)"
name: "rdf-rdfa-parser-opendocumentobjectmodel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-rdfa-parser-opendocumentobjectmodel/"
description: "RDF::RDFa::Parser::OpenDocumentObjectModel – DOM representation of an OpenDocument Format 1.2 file"
---

<p>RDF::RDFa::Parser::OpenDocumentObjectModel – DOM representation of an OpenDocument Format 1.2 file</p> <h2>DESCRIPTION</h2>
<p>You should hopefully not need to use this module to be able to use RDF::RDFa::Parser. It's used internally by the parser to deal with OpenDocument Format input.</p>
<p>This class provides a &quot;new&quot; constructor and &quot;parse_file&quot;, &quot;parse_fh&quot; and &quot;parse_string&quot; methods offering rought compatibility with the parsing interface described in XML::LibXML::Parser.</p>
<p>It represents an OpenDocument Format 1.2 file (internally a ZIP file containing various XML, RDF/XML and other files) into a single XML::LibXML::Document with a root element &quot;od:Document&quot;. The root element has several child elements with tag names &quot;od:Data&quot; and &quot;od:Meta&quot; which each contain a single child corresponding to the root element of (respectively) an XML or RDF/XML file found inside the ZIP. (&quot;od:Data&quot; and &quot;od:Meta&quot; elements each have a &quot;file&quot; attribute indicating which file.) This representation is necessarily different to the &quot;Flat XML&quot; format offered by OpenOffice - trust me.</p>
<p>The &quot;od&quot; namespace URI is &lt;http://purl.org/NET/cpan-uri/dist/RDF-RDFa-Parser/opendocument-dom-wrapper&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::RDFa::Parser.</p>
<p>XML::LibXML::Parser, HTML::HTML5::Parser.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
