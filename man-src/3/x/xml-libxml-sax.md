---
title: "XML::LibXML::SAX(3)"
name: "xml-libxml-sax"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-sax/"
description: "XML::LibXML::SAX – XML::LibXML direct SAX parser"
---

<p>XML::LibXML::SAX – XML::LibXML direct SAX parser</p> <h2>DESCRIPTION</h2>
<p>XML::LibXML provides an interface to libxml2 direct SAX interface. Through this interface it is possible to generate SAX events directly while parsing a document. While using the SAX parser XML::LibXML will not create a DOM Document tree.</p>
<p>Such an interface is useful if very large XML documents have to be processed and no DOM functions are required. By using this interface it is possible to read data stored within an XML document directly into the application data structures without loading the document into memory.</p>
<p>The SAX interface of XML::LibXML is based on the famous XML::SAX interface. It uses the generic interface as provided by XML::SAX::Base.</p>
<p>Additionally to the generic functions, which are only able to process entire documents, XML::LibXML::SAX provides <b><i>parse_chunk()</i></b><i></i>. This method generates SAX events from well balanced data such as is often provided by databases.</p> <h2>FEATURES</h2>
<p><i>NOTE:</i> This feature is experimental.</p>
<p>You can enable character data joining which may yield a significant speed boost in your XML processing in lower markup ratio situations by enabling the http://xmlns.perl.org/sax/join-character-data feature of this parser. This is done via the set_feature method like this:</p>

<pre>  $p-&gt;set_feature('http://xmlns.perl.org/sax/join-character-data', 1);
</pre>
<p>You can also specify a 0 to disable. The default is to have this feature disabled.</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
