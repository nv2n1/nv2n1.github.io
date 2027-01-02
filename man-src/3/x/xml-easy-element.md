---
title: "XML::Easy::Element(3)"
name: "xml-easy-element"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy-element/"
description: "XML::Easy::Element – abstract form of XML element"
---

<p>XML::Easy::Element – abstract form of XML element</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Easy::Element;
    $element = XML::Easy::Element-&gt;new("a", { href =&gt; "#there" },
                $content);
    $type_name = $element-&gt;type_name;
    $attributes = $element-&gt;attributes;
    $href = $element-&gt;attribute("href");
    $content = $element-&gt;content_object;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents an XML element, a node in the tree making up an XML document. This is in an abstract form, intended for general manipulation. It is completely isolated from the textual representation of XML, and holds only the meaningful content of the element. The data in an element object cannot be modified: different data requires the creation of a new object.</p>
<p>The properties of an XML element are of three kinds. Firstly, the element has exactly one type, which is referred to by a name. Secondly, the element has a set of zero or more attributes. Each attribute consists of a name, which is unique among the attributes of the element, and a value, which is a string of characters. Finally, the element has content, which is a sequence of zero or more characters and (recursively) elements, interspersed in any fashion.</p>
<p>The element type name and attribute names all follow the XML syntax for names. This allows the use of a wide set of Unicode characters, with some restrictions. Attribute values and character content can use almost all Unicode characters, with only a few characters (such as most of the ASCII control characters) prohibited by the specification from being directly represented in XML.</p>
<p>This class is not meant to be subclassed. XML elements are unextendable, dumb data. Element objects are better processed using the functions in XML::Easy::NodeBasics than using the methods of this class.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>XML::Easy::Element-&gt;new(TYPE_NAME, ATTRIBUTES, CONTENT)</dt> 
<dd>Constructs and returns a new element object with the specified properties. <i>TYPE_NAME</i> must be a string. <i>ATTRIBUTES</i> must be a reference to a hash in the same form that is returned by the accessor method &quot;attributes&quot; (below). <i>CONTENT</i> must be a reference to either an XML::Easy::Content object or a twine array (see &quot;Twine&quot; in XML::Easy::NodeBasics). All are checked for validity, against the XML 1.0 specification, and the function &quot;die&quot;s if any are invalid.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$element-&gt;type_name</dt> 
<dd>Returns the element type name, as a string.</dd> 
<dt>$element-&gt;attributes</dt> 
<dd>Returns a reference to a hash encapsulating the element's attributes. In the hash, each key is an attribute name, and the corresponding value is the attribute's value as a string. <p>The returned hash must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification. As a side effect, the read-only-ness may make lookup of any non-existent attribute generate an exception rather than returning &quot;undef&quot;.</p> </dd> 
<dt>$element-&gt;attribute(NAME)</dt> 
<dd>Looks up a specific attribute of the element. The supplied <i>NAME</i> must be a string containing a valid attribute name. If there is an attribute by that name then its value is returned, as a string. If there is no such attribute then &quot;undef&quot; is returned.</dd> 
<dt>$element-&gt;content_object</dt> 
<dd>Returns a reference to an XML::Easy::Content object encapsulating the element's content.</dd> 
<dt>$element-&gt;content_twine</dt> 
<dd>Returns a reference to a twine array (see &quot;Twine&quot; in XML::Easy::NodeBasics) listing the element's content. <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>$element-&gt;content</dt> 
<dd>Deprecated alias for the &quot;content_twine&quot; method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy::Content, XML::Easy::NodeBasics</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009 PhotoBox Ltd</p>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
