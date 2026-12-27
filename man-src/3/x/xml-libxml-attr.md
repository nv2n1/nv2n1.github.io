---
title: "XML::LibXML::Attr(3)"
name: "xml-libxml-attr"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-attr/"
description: "XML::LibXML::Attr – XML::LibXML Attribute Class"
---

<p>XML::LibXML::Attr – XML::LibXML Attribute Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  # Only methods specific to Attribute nodes are listed here,
  # see the XML::LibXML::Node manpage for other methods
  $attr = XML::LibXML::Attr-&gt;new($name [,$value]);
  $string = $attr-&gt;getValue();
  $string = $attr-&gt;value;
  $attr-&gt;setValue( $string );
  $node = $attr-&gt;getOwnerElement();
  $attr-&gt;setNamespace($nsURI, $prefix);
  $bool = $attr-&gt;isId;
  $string = $attr-&gt;serializeContent;</code></pre><h2>DESCRIPTION</h2>
<p>This is the interface to handle Attributes like ordinary nodes. The naming of the class relies on the W3C DOM documentation.</p> <h2>METHODS</h2>
<p>The class inherits from XML::LibXML::Node. The documentation for Inherited methods is not listed here.</p>
<p>Many functions listed here are extensively documented in the DOM Level 3 specification (&lt;http://www.w3.org/TR/DOM-Level-3-Core/&gt;). Please refer to the specification for extensive documentation.</p>
<dl> 
<dt>new</dt> 
<dd> <pre>  $attr = XML::LibXML::Attr-&gt;new($name [,$value]);
    </pre> <p>Class constructor. If you need to work with ISO encoded strings, you should <i>always</i> use the &quot;createAttribute&quot; of XML::LibXML::Document.</p> </dd> 
<dt>getValue</dt> 
<dd> <pre>  $string = $attr-&gt;getValue();
    </pre> <p>Returns the value stored for the attribute. If undef is returned, the attribute has no value, which is different of being &quot;not specified&quot;.</p> </dd> 
<dt>value</dt> 
<dd> <pre>  $string = $attr-&gt;value;
    </pre> <p>Alias for <b><i>getValue()</i></b><i></i></p> </dd> 
<dt>setValue</dt> 
<dd> <pre>  $attr-&gt;setValue( $string );
    </pre> <p>This is needed to set a new attribute value. If ISO encoded strings are passed as parameter, the node has to be bound to a document, otherwise the encoding might be done incorrectly.</p> </dd> 
<dt>getOwnerElement</dt> 
<dd> <pre>  $node = $attr-&gt;getOwnerElement();
    </pre> <p>returns the node the attribute belongs to. If the attribute is not bound to a node, undef will be returned. Overwriting the underlying implementation, the <i>parentNode</i> function will return undef, instead of the owner element.</p> </dd> 
<dt>setNamespace</dt> 
<dd> <pre>  $attr-&gt;setNamespace($nsURI, $prefix);
    </pre> <p>This function tries to bound the attribute to a given namespace. If $nsURI is undefined or empty, the function discards any previous association of the attribute with a namespace. If the namespace was not previously declared in the context of the attribute, this function will fail. In this case you may wish to call <b>setNamespace()</b> on the ownerElement. If the namespace URI is non-empty and declared in the context of the attribute, but only with a different (non-empty) prefix, then the attribute is still bound to the namespace but gets a different prefix than $prefix. The function also fails if the prefix is empty but the namespace URI is not (because unprefixed attributes should by definition belong to no namespace). This function returns 1 on success, 0 otherwise.</p> </dd> 
<dt>isId</dt> 
<dd> <pre>  $bool = $attr-&gt;isId;
    </pre> <p>Determine whether an attribute is of type ID. For documents with a DTD, this information is only available if DTD loading/validation has been requested. For HTML documents parsed with the HTML parser ID detection is done automatically. In XML documents, all &quot;xml:id&quot; attributes are considered to be of type ID.</p> </dd> 
<dt>serializeContent($docencoding)</dt> 
<dd> <pre>  $string = $attr-&gt;serializeContent;
    </pre> <p>This function is not part of DOM API. It returns attribute content in the form in which it serializes into XML, that is with all meta-characters properly quoted and with raw entity references (except for entities expanded during parse time). Setting the optional $docencoding flag to 1 enforces document encoding for the output string (which is then passed to Perl as a byte string). Otherwise the string is passed to Perl as (UTF-8 encoded) characters.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
