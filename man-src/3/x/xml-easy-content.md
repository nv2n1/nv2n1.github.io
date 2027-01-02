---
title: "XML::Easy::Content(3)"
name: "xml-easy-content"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy-content/"
description: "XML::Easy::Content – abstract form of XML content"
---

<p>XML::Easy::Content – abstract form of XML content</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::Easy::Content;
    $content = XML::Easy::Content-&gt;new([
                    "foo",
                    $subelement,
                    "bar",
                ]);
    $twine = $content-&gt;twine;</code></pre><h2>DESCRIPTION</h2>
<p>An object of this class represents a chunk of XML content, the kind of matter that can be contained within an XML element. This is in an abstract form, intended for general manipulation. It is completely isolated from the textual representation of XML, and holds only the meaningful content of the chunk. The data in a content object cannot be modified: different data requires the creation of a new object.</p>
<p>An XML content chunk consists of a sequence of zero or more characters and XML elements, interspersed in any fashion. Character content can use almost all Unicode characters, with only a few characters (such as most of the ASCII control characters) prohibited by the specification from being directly represented in XML. Each XML element in a content chunk itself recursively contains a chunk of content, in addition to having attached metadata.</p>
<p>This class is not meant to be subclassed. XML content is unextendable, dumb data. Content objects are better processed using the functions in XML::Easy::NodeBasics than using the methods of this class.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>XML::Easy::Content-&gt;new(TWINE)</dt> 
<dd>Constructs and returns a new content chunk object with the specified content. <i>TWINE</i> must be a reference to an array listing the chunk's content in twine form (see &quot;Twine&quot; in XML::Easy::NodeBasics). The content is checked for validity, against the XML 1.0 specification, and the function &quot;die&quot;s if it is invalid.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$content-&gt;twine</dt> 
<dd>Returns a reference to an array listing the chunk's content in twine form (see &quot;Twine&quot; in XML::Easy::NodeBasics). <p>The returned array must not be subsequently modified. If possible, it will be marked as read-only in order to prevent modification.</p> </dd> 
<dt>$content-&gt;content</dt> 
<dd>Deprecated alias for the &quot;twine&quot; method.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy::Element, XML::Easy::NodeBasics</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008, 2009 PhotoBox Ltd</p>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
