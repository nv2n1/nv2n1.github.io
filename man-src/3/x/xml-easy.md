---
title: "XML::Easy(3)"
name: "xml-easy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy/"
description: "XML::Easy – XML processing with a clean interface"
---

<p>XML::Easy – XML processing with a clean interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Easy::NodeBasics qw(xml_element xml_e_attribute);
    use XML::Easy::Text qw(xml10_read_document xml10_write_document);
    $element = xml_element("a", { href =&gt; "there" }, "there");
    $element = xml10_read_document('&lt;a href="there"&gt;there&lt;/a&gt;');
    $href = xml_e_attribute($element, "href");
    $text = xml10_write_document($element);
    # see specific modules for many more functions</code></pre><h2>DESCRIPTION</h2>
<p>XML::Easy is a collection of modules relating to the processing, parsing, and serialisation of XML data. It is oriented towards the use of XML to represent data for interchange purposes, rather than the use of XML as markup of principally textual data. It does not perform any schema processing, and does not interpret DTDs or any other kind of schema. It adheres strictly to the XML specification, in all its awkward details, except for the aforementioned DTDs.</p>
<p>XML::Easy strictly separates the in-program manipulation of XML data from the processing of the textual form of XML. This shields the XML user from the inconvenient and obscure aspects of XML syntax. XML data nodes are mainly processed in a clean functional style, using the XML::Easy::NodeBasics module. In the (very likely) event that an application requires some more purpose-specific XML data processing facilities, they are readily built on top of XML::Easy::NodeBasics, retaining the abstraction from textual XML.</p>
<p>When XML must be handled in textual form, for input and output, the XML::Easy::Text module supplies a parser and a serialiser. The interfaces here, too, are functional in nature.</p>
<p>There are other modules for some ancillary aspects of XML processing.</p> <h3>Minimum Perl Version</h3>
<p>While the code in this library's modules was originally written to accommodate perl-5.8, its prerequisites are in large part no longer working on that version of <i>perl</i>. So as of XML-Easy-0.012 we will set perl-5.10.1 as our recommended minimum Perl version.</p> <h2>MODULES</h2>
<p>The modules in the XML::Easy distribution are:</p>
<dl> 
<dt>XML::Easy</dt> 
<dd>This document. For historical reasons, this can also be loaded as a module, and (though it is deprecated) some of the functions from XML::Easy::Text can be imported from here.</dd> 
<dt>XML::Easy::Classify</dt> 
<dd>This module provides various type-testing functions, relating to data types used in the XML::Easy ensemble. These are mainly intended to be used to enforce validity of data being processed by XML-related functions.</dd> 
<dt>XML::Easy::Content</dt> 
 
<dt>XML::Easy::Element</dt> 
<dd>These are classes used to represent XML data for general manipulation. Objects of these classes hold the meaningful content of the data, independent of textual representation. The data in these nodes cannot be modified: different data requires new nodes.</dd> 
<dt>XML::Easy::NodeBasics</dt> 
<dd>This module supplies functions concerned with the creation, examination, and other manipulation of XML data nodes (content chunks and elements). The nodes are dumb data objects, best manipulated using plain functions such as the ones in this module.</dd> 
<dt>XML::Easy::Syntax</dt> 
<dd>This module supplies Perl regular expressions describing the grammar of XML 1.0. This is intended to support doing irregular things with XML, rather than for normal parsing.</dd> 
<dt>XML::Easy::Text</dt> 
<dd>This module supplies functions that parse and serialise XML data as text according to the XML 1.0 specification.</dd>
</dl> <h2>OTHER DISTRIBUTIONS</h2>
<p>Other CPAN distributions that work with XML::Easy are:</p>
<dl> 
<dt>Test::XML::Easy</dt> 
<dd>A testing tool, providing Test::More-style functions that check whether XML nodes are as expected.</dd> 
<dt>XML::Easy::ProceduralWriter</dt> 
<dd>Provides a way to construct XML data nodes by procedural code. Some programmers will find this more comfortable than the functional style offered by XML::Easy::NodeBasics.</dd> 
<dt>XML::Easy::SimpleSchemaUtil</dt> 
<dd>Helps to parse things that are encoded in XML in common ways.</dd> 
<dt>&quot;XML::Easy::Transform::&quot;</dt> 
<dd>This namespace exists to contain modules that perform transformations on XML documents, or parts thereof, in the form of XML::Easy::Element and XML::Easy::Content nodes.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy::Classify, XML::Easy::NodeBasics, XML::Easy::Syntax, XML::Easy::Text, &lt;http://www.w3.org/TR/REC-xml/&gt;</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt; (deceased March 10 2025)</p> <h3>Maintainer</h3>
<p>James E Keenan (jkeenan@cpan.org), beginning with version 0.012</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009 PhotoBox Ltd</p>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
