---
title: "XML::GRDDL::Transformation(3)"
name: "xml-grddl-transformation"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-grddl-transformation/"
description: "XML::GRDDL::Transformation – represents a transformation"
---

<p>XML::GRDDL::Transformation – represents a transformation</p> <h2>DESCRIPTION</h2>
<p>The interface is a little weird.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;XML::GRDDL::Transformation-&gt;new($turi, $duri, [$grddl])&quot;</dt> 
<dd>Constructs a new transformation object. <p>$turi is the URI of the transformation itself; $duri is the document URI, used for sending an HTTP Referer header, and for resolving relative URIs found in the document; $grddl is an XML::GRDDL object used as a cache between requests, and used for its &quot;ua&quot; method.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;$transformation-&gt;uri&quot;</dt> 
<dd>Returns the URI of the transformation.</dd> 
<dt>&quot;$transformation-&gt;transform($xml)&quot;</dt> 
<dd>Transforms some XML, either an a well-formed XML string, or an XML::LibXML::Document. Returns a string. <p>If called in list context returns a string, media type pair.</p> </dd> 
<dt>&quot;$transformation-&gt;model($xml)&quot;</dt> 
<dd>Transforms some XML and then parses the result as RDF. Returns an RDF::Trine::Model. <p>The intermediate RDF format can be any format supported by RDF::RDFa::Parser or RDF::Trine::Parser, including RDF/XML, Turtle and XHTML+RDFa.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::GRDDL.</p>
<p>XML::GRDDL::Transformation::XSLT_1, XML::GRDDL::Transformation::RDF_EASE.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
