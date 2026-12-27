---
title: "XML::LibXML::Comment(3)"
name: "xml-libxml-comment"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-comment/"
description: "XML::LibXML::Comment – XML::LibXML Comment Class"
---

<p>XML::LibXML::Comment – XML::LibXML Comment Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Comment nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  $node = XML::LibXML::Comment-&gt;new( $content );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides all functions of XML::LibXML::Text, but for comment nodes. This can be done, since only the output of the node types is different, but not the data structure. :-)</p> <h2>METHODS</h2>
<p>The class inherits from XML::LibXML::Node. The documentation for Inherited methods is not listed here.</p>
<p>Many functions listed here are extensively documented in the DOM Level 3 specification (&lt;http://www.w3.org/TR/DOM-Level-3-Core/&gt;). Please refer to the specification for extensive documentation.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>  $node = XML::LibXML::Comment-&gt;new( $content );
    </pre> <p>The constructor is the only provided function for this package. It is required, because <i>libxml2</i> treats text nodes and comment nodes slightly differently.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
