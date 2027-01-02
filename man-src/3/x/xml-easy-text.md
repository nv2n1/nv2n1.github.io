---
title: "XML::Easy::Text(3)"
name: "xml-easy-text"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy-text/"
description: "XML::Easy::Text – XML parsing and serialisation"
---

<p>XML::Easy::Text – XML parsing and serialisation</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Easy::Text qw(
        xml10_read_content_object xml10_read_element
        xml10_read_document xml10_read_extparsedent_object);
    $content = xml10_read_content_object($text);
    $element = xml10_read_element($text);
    $element = xml10_read_document($text);
    $content = xml10_read_extparsedent_object($text);
    use XML::Easy::Text qw(
        xml10_write_content xml10_write_element
        xml10_write_document xml10_write_extparsedent);
    $text = xml10_write_content($content);
    $text = xml10_write_element($element);
    $text = xml10_write_document($element, "UTF-8");
    $text = xml10_write_extparsedent($content, "UTF-8");</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies functions that parse and serialise XML data according to the XML 1.0 specification.</p>
<p>This module is oriented towards the use of XML to represent data for interchange purposes, rather than the use of XML as markup of principally textual data. It does not perform any schema processing, and does not interpret DTDs or any other kind of schema. It adheres strictly to the XML specification, in all its awkward details, except for the aforementioned DTDs.</p>
<p>XML data in memory is represented using a tree of XML::Easy::Content and XML::Easy::Element objects. Such a tree encapsulates all the structure and data content of an XML element or document, without any irrelevant detail resulting from the textual syntax. These node trees are readily manipulated by the functions in XML::Easy::NodeBasics.</p>
<p>The functions of this module are implemented in C for performance, with a pure Perl backup version (which has good performance compared to other pure Perl parsers) for systems that can't handle XS modules.</p> <h2>FUNCTIONS</h2>
<p>All functions &quot;die&quot; on error.</p> <h3>Parsing</h3>
<p>These function take textual XML and extract the abstract XML content. In the terminology of the XML specification, they constitute a non-validating processor: they check for well-formedness of the XML, but not for adherence of the content to any schema.</p>
<p>The inputs (to be parsed) for these functions are always character strings. XML text is frequently encoded using UTF-8, or some other Unicode encoding, so that it can contain characters from the full Unicode repertoire. In that case, something must perform UTF-8 decoding (or decoding of some other character encoding) to convert the octets of a file to the characters on which these functions operate. A Perl I/O layer can do the job (see perlio), or it can be performed explicitly using the &quot;decode&quot; function in the Encode module.</p>
<dl> 
<dt>xml10_read_content_object(TEXT)</dt> 
<dd><i>TEXT</i> must be a character string. It is parsed against the <b>content</b> production of the XML 1.0 grammar; i.e., as a sequence of the kind of matter that can appear between the start-tag and end-tag of an element. Returns a reference to an XML::Easy::Content object. <p>Normally one would not want to use this function directly, but prefer the higher-level &quot;xml10_read_document&quot; function. This function exists for the construction of custom XML parsers in situations that don't match the full XML grammar.</p> </dd> 
<dt>xml10_read_content_twine(TEXT)</dt> 
<dd>Performs the same parsing job as &quot;xml10_read_content_object&quot;, but returns the resulting content chunk in the form of twine (see &quot;Twine&quot; in XML::Easy::NodeBasics) rather than a content object. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>xml10_read_content(TEXT)</dt> 
<dd>Deprecated alias for &quot;xml10_read_content_twine&quot;.</dd> 
<dt>xml10_read_element(TEXT)</dt> 
<dd><i>TEXT</i> must be a character string. It is parsed against the <b>element</b> production of the XML 1.0 grammar; i.e., as an item bracketed by tags and containing content that may recursively include other elements. Returns a reference to an XML::Easy::Element object. <p>Normally one would not want to use this function directly, but prefer the higher-level &quot;xml10_read_document&quot; function. This function exists for the construction of custom XML parsers in situations that don't match the full XML grammar.</p> </dd> 
<dt>xml10_read_document(TEXT)</dt> 
<dd><i>TEXT</i> must be a character string. It is parsed against the <b>document</b> production of the XML 1.0 grammar; i.e., as a root element (possibly containing subelements) optionally preceded and followed by non-content matter, possibly headed by an XML declaration. (A document type declaration is <i>not</i> accepted; this module does not process schemata.) Returns a reference to an XML::Easy::Element object which represents the root element. Nothing is returned relating to the XML declaration or other non-content matter. <p>This is the most likely function to use to process incoming XML data. Beware that the encoding declaration in the XML declaration, if any, does not affect the interpretation of the input as a sequence of characters.</p> </dd> 
<dt>xml10_read_extparsedent_object(TEXT)</dt> 
<dd><i>TEXT</i> must be a character string. It is parsed against the <b>extParsedEnt</b> production of the XML 1.0 grammar; i.e., as a sequence of content (containing character data and subelements), possibly headed by a text declaration (which is similar to, but not the same as, an XML declaration). Returns a reference to an XML::Easy::Content object. <p>This is a relatively obscure part of the XML grammar, used when a subpart of a document is stored in a separate file. You're more likely to require the &quot;xml10_read_document&quot; function.</p> </dd> 
<dt>xml10_read_extparsedent_twine(TEXT)</dt> 
<dd>Performs the same parsing job as &quot;xml10_read_extparsedent_object&quot;, but returns the resulting content chunk in the form of twine (see &quot;Twine&quot; in XML::Easy::NodeBasics) rather than a content object. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>xml10_read_extparsedent(TEXT)</dt> 
<dd>Deprecated alias for &quot;xml10_read_extparsedent_twine&quot;.</dd>
</dl> <h3>Serialisation</h3>
<p>These function take abstract XML data and serialise it as textual XML. They do not perform indentation, default attribute suppression, or any other schema-dependent processing.</p>
<p>The outputs of these functions are always character strings. XML text is frequently encoded using UTF-8, or some other Unicode encoding, so that it can contain characters from the full Unicode repertoire. In that case, something must perform UTF-8 encoding (or encoding of some other character encoding) to convert the characters generated by these functions to the octets of a file. A Perl I/O layer can do the job (see perlio), or it can be performed explicitly using the &quot;encode&quot; function in the Encode module.</p>
<dl> 
<dt>xml10_write_content(CONTENT)</dt> 
<dd><i>CONTENT</i> must be a reference to either an XML::Easy::Content object or a twine array (see &quot;Twine&quot; in XML::Easy::NodeBasics). The XML 1.0 textual representation of that content is returned.</dd> 
<dt>xml10_write_element(ELEMENT)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. The XML 1.0 textual representation of that element is returned.</dd> 
<dt>xml10_write_document(ELEMENT[, ENCODING])</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. The XML 1.0 textual form of a document with that element as the root element is returned. The document includes an XML declaration. If <i>ENCODING</i> is supplied, it must be a valid character encoding name, and the XML declaration specifies it in an encoding declaration. (The returned string consists of unencoded characters regardless of the encoding specified.)</dd> 
<dt>xml10_write_extparsedent(CONTENT[, ENCODING])</dt> 
<dd><i>CONTENT</i> must be a reference to either an XML::Easy::Content object or a twine array (see &quot;Twine&quot; in XML::Easy::NodeBasics). The XML 1.0 textual form of an external parsed entity encapsulating that content is returned. If <i>ENCODING</i> is supplied, it must be a valid character encoding name, and the returned entity includes a text declaration that specifies the encoding name in an encoding declaration. (The returned string consists of unencoded characters regardless of the encoding specified.)</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy::NodeBasics, XML::Easy::Syntax, &lt;http://www.w3.org/TR/REC-xml/&gt;</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009 PhotoBox Ltd</p>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
