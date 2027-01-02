---
title: "XML::Normalize::LibXML(3)"
name: "xml-normalize-libxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-normalize-libxml/"
description: "XML::Normalize::LibXML – simple whitespace striping functions"
---

<p>XML::Normalize::LibXML – simple whitespace striping functions</p> <h2>SYNOPSIS</h2>
<pre><code>use XML::Normalize::LibXML qw(trim xml_normalize xml_strip_whitespace);
$greeting=trim(" hallo world "); # returns "hallo world" xml_normalize($dom-&gt;getDocumentElement()); xml_strip_whitespace($dom-&gt;getDocumentElement());</code></pre><h2>DESCRIPTION</h2>
<p>This module provides simple whitespace striping and text-node normalizing functions.</p> <h3>trim($string)</h3>
<p>Returns the string with any whitespace occuring at its beginning or end removed.</p> <h3>xml_normalize($dom)</h3>
<p>Puts all Text nodes in the full depth of the sub-tree underneath this Element into a normal form where only markup (e.g., tags, comments, processing instructions, CDATA sections, and entity references) separates Text nodes, i.e., there are no adjacent Text nodes. This can be used to ensure that the DOM view of a document is the same as if it were saved and re-loaded, and is useful when operations (such as XPointer lookups) that depend on a particular document tree structure are to be used.</p> <h3>&quot;xml_strip_whitespace($dom [,$include_attributes])&quot;</h3>
<p>Normalizes the subtree and trims whitespace from all Text nodes within the subtree. If the optional argument $include_attributes is defined and non-zero, this function trims whitespace also from all Attribute nodes.</p> <h3>xml_strip_element($node)</h3>
<p>Removes leading and trailing whitespace from a given element.</p> <h2>AUTHOR</h2>
<p>Petr Pajas, pajas@matfyz.cz</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2003 Petr Pajas, All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::LibXML</p>
