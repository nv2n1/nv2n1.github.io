---
title: "XML::Easy::NodeBasics(3)"
name: "xml-easy-nodebasics"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy-nodebasics/"
description: "XML::Easy::NodeBasics – basic manipulation of XML data nodes"
---

<p>XML::Easy::NodeBasics – basic manipulation of XML data nodes</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Easy::NodeBasics qw(xml_content_object xml_element);
    $content = xml_content_object("this", "&amp;", "that");
    $content = xml_content_object(@sublems);
    $element = xml_element("a", { href =&gt; "there" }, "there");
    $element = xml_element("div", @subelems);
    use XML::Easy::NodeBasics qw(
        xml_c_content_object xml_c_content_twine);
    $content = xml_c_content_object($content);
    $twine = xml_c_content_twine($content);
    use XML::Easy::NodeBasics qw(
        xml_e_type_name
        xml_e_attributes xml_e_attribute
        xml_e_content_object);
    $type_name = xml_e_type_name($element);
    $attributes = xml_e_attributes($element);
    $href = xml_e_attribute($element, "href");
    $content = xml_e_content_object($element);
    use XML::Easy::NodeBasics qw(
        xml_c_equal xml_e_equal xml_c_unequal xml_e_unequal);
    if(xml_c_equal($content0, $content1)) { ...
    if(xml_e_equal($element0, $element1)) { ...
    if(xml_c_unequal($content0, $content1)) { ...
    if(xml_e_unequal($element0, $element1)) { ...</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies functions concerned with the creation, examination, and other manipulation of XML data nodes (content chunks and elements). The nodes are dumb data objects, best manipulated using plain functions such as the ones in this module.</p>
<p>The nodes are objects of the classes XML::Easy::Content and XML::Easy::Element. The data contained within an existing node cannot be modified. This means that references to nodes can be copied and passed around arbitrarily, without worrying about who might write to them, or deep versus shallow copying. As a result, tasks that you might think of as &quot;modifying an XML node&quot; actually involve creating a new node.</p>
<p>The node classes do not have any interesting object-oriented behaviour, and their minimalistic methods are not meant to be called directly. Instead, node creation and examination should be performed using the functions of this module.</p> <h3>Twine</h3>
<p>For the purposes of examining what is contained within a chunk of content, there is a standard representation of content known as &quot;twine&quot;. (It's stronger than a string, and has an alternating structure as will be described.)</p>
<p>A piece of twine is a reference to an array with an odd number of members. The first and last members, and all members in between with an even index, are strings giving the chunk's character data. Each member with an odd index is a reference to an XML::Easy::Element object, representing an XML element contained directly within the chunk. Any of the strings may be empty, if the chunk has no character data between subelements or at the start or end of the chunk.</p>
<p>When not looking inside a content chunk, it is preferred to represent it in encapsulated form as an XML::Easy::Content object.</p> <h2>FUNCTIONS</h2>
<p>Each function has two names. There is a longer descriptive name, and a shorter name to spare screen space and the programmer's fingers.</p> <h3>Construction</h3>
<p>The construction functions each accept any number of items of XML content. These items may be supplied in any of several forms. Content item types may be mixed arbitrarily, in any sequence. The permitted forms of content item are:</p>
<dl> 
<dt>character data</dt> 
<dd>A plain string of characters that are acceptable to XML.</dd> 
<dt>element</dt> 
<dd>A reference to an XML::Easy::Element object representing an XML element.</dd> 
<dt>content object</dt> 
<dd>A reference to an XML::Easy::Content object representing a chunk of XML content.</dd> 
<dt>twine array</dt> 
<dd>A reference to a twine array listing a chunk of XML content.</dd>
</dl>
<p>The construction functions are:</p>
<dl> 
<dt>xml_content_object(ITEM ...)</dt> 
 
<dt>xc(ITEM ...)</dt> 
<dd>Constructs and returns a XML content object based on a list of constituents. Any number of <i>ITEM</i>s (zero or more) may be supplied; each one must be a content item of a permitted type. All the constituents are checked for validity, against the XML 1.0 specification, and the function &quot;die&quot;s if any are invalid. <p>All the supplied content items are concatenated to form a single chunk. The function returns a reference to an XML::Easy::Content object.</p> </dd> 
<dt>xml_content_twine(ITEM ...)</dt> 
 
<dt>xct(ITEM ...)</dt> 
<dd>Performs the same construction job as &quot;xml_content_object&quot;, but returns the resulting content chunk in the form of twine rather than a content object. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>xml_content(ITEM ...)</dt> 
<dd>Deprecated alias for &quot;xml_content_twine&quot;.</dd> 
<dt>xml_element(TYPE_NAME, ITEM ...)</dt> 
 
<dt>xe(TYPE_NAME, ITEM ...)</dt> 
<dd>Constructs and returns an XML::Easy::Element object, representing an XML element, based on a list of consitutents. <i>TYPE_NAME</i> must be a string, and gives the name of the element's type. Any number of <i>ITEM</i>s (zero or more) may be supplied; each one must be either a content item of a permitted type or a reference to a hash of attributes. All the constituents are checked for validity, against the XML 1.0 specification, and the function &quot;die&quot;s if any are invalid. <p>All the attributes supplied are gathered together to form the element's attribute set. It is an error if an attribute name has been used more than once (even if the same value was given each time). All the supplied content items are concatenated to form the element's content. The function returns a reference to an XML::Easy::Element object.</p> </dd>
</dl> <h3>Examination of content chunks</h3>
<dl> 
<dt>xml_c_content_object(CONTENT)</dt> 
 
<dt>xc_cont(CONTENT)</dt> 
<dd><i>CONTENT</i> must be a reference to either an XML::Easy::Content object or a twine array. Returns a reference to an XML::Easy::Content object encapsulating the content.</dd> 
<dt>xml_c_content_twine(CONTENT)</dt> 
 
<dt>xc_twine(CONTENT)</dt> 
<dd><i>CONTENT</i> must be a reference to either an XML::Easy::Content object or a twine array. Returns a reference to a twine array listing the content. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>xml_c_content(CONTENT)</dt> 
<dd>Deprecated alias for &quot;xml_c_content_twine&quot;.</dd>
</dl> <h3>Examination of elements</h3>
<dl> 
<dt>xml_e_type_name(ELEMENT)</dt> 
 
<dt>xe_type(ELEMENT)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. Returns the element's type's name, as a string.</dd> 
<dt>xml_e_attributes(ELEMENT)</dt> 
 
<dt>xe_attrs(ELEMENT)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. Returns a reference to a hash encapsulating the element's attributes. In the hash, each key is an attribute name, and the corresponding value is the attribute's value as a string. <p>The returned hash must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification. As a side effect, the read-only-ness may make lookup of any non-existent attribute generate an exception rather than returning &quot;undef&quot;.</p> </dd> 
<dt>xml_e_attribute(ELEMENT, NAME)</dt> 
 
<dt>xe_attr(ELEMENT, NAME)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. Looks up a specific attribute of the element, by a name supplied as a string. If there is an attribute by that name then its value is returned, as a string. If there is no such attribute then &quot;undef&quot; is returned.</dd> 
<dt>xml_e_content_object(ELEMENT)</dt> 
 
<dt>xe_cont(ELEMENT)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. Returns a reference to an XML::Easy::Content object encapsulating the element's content.</dd> 
<dt>xml_e_content_twine(ELEMENT)</dt> 
 
<dt>xe_twine(ELEMENT)</dt> 
<dd><i>ELEMENT</i> must be a reference to an XML::Easy::Element object. Returns a reference to a twine array listing the element's content. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>xml_e_content(ELEMENT)</dt> 
<dd>Deprecated alias for &quot;xml_e_content_twine&quot;.</dd>
</dl> <h3>Comparison</h3>
<dl> 
<dt>xml_c_equal(A, B)</dt> 
 
<dt>xc_eq(A, B)</dt> 
<dd><i>A</i> and <i>B</i> must each be a reference to either an XML::Easy::Content object or a twine array. Returns true if they represent exactly the same content, and false if they do not.</dd> 
<dt>xml_e_equal(A, B)</dt> 
 
<dt>xe_eq(A, B)</dt> 
<dd><i>A</i> and <i>B</i> must each be a reference to an XML::Easy::Element object. Returns true if they represent exactly the same element, and false if they do not.</dd> 
<dt>xml_c_unequal(A, B)</dt> 
 
<dt>xc_ne(A, B)</dt> 
<dd><i>A</i> and <i>B</i> must each be a reference to either an XML::Easy::Content object or a twine array. Returns true if they do not represent exactly the same content, and false if they do.</dd> 
<dt>xml_e_unequal(A, B)</dt> 
 
<dt>xe_ne(A, B)</dt> 
<dd><i>A</i> and <i>B</i> must each be a reference to an XML::Easy::Element object. Returns true if they do not represent exactly the same element, and false if they do.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy::Classify, XML::Easy::Content, XML::Easy::Element, XML::Easy::ProceduralWriter, XML::Easy::SimpleSchemaUtil, XML::Easy::Text</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
