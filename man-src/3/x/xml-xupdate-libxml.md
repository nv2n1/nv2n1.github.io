---
title: "XML::XUpdate::LibXML(3)"
name: "xml-xupdate-libxml"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xupdate-libxml/"
description: "XML::XUpdate::LibXML – Simple implementation of XUpdate format"
---

<p>XML::XUpdate::LibXML – Simple implementation of XUpdate format</p> <h2>SYNOPSIS</h2>
<pre><code>use XML::LibXML; use XML::XUpdate::LibXML;
$parser = XML::LibXML-&gt;new(); $dom = $parser-&gt;parse_file("mydoc.xml"); $actions = $parser-&gt;parse_file("update.xml");
$xupdate = XML::XUpdate::LibXML-&gt;new(); $xupdate-&gt;process($dom-&gt;getDocumentElement(), $actions); print $dom-&gt;toString(),"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the XUpdate format described in XUpdate Working Draft from 2000-09-14 (http://www.xmldb.org/xupdate/xupdate-wd.html). The implementation is based on XML::LibXML DOM API.</p> <h3>&quot;new&quot;</h3>
<pre>    my $xupdate = XML::XUpdate::LibXML-&gt;new();
</pre>
<p>Creates a new XUpdate object. You may use this object to update several different DOM trees using several different XUpdate descriptions. The advantage of it is that an xupdate object remembers values all variables declared in XUpdate documents.</p> <h3>&quot;$xupdate-&gt;registerNs($prefix,$uri)&quot;</h3>
<p>Tell the XPath engine to resolve given namespace prefix as the given namespace URI. This is particularly useful to bind a default namespace to a prefix because XPath doesn't honour default namespaces.</p> <h3>&quot;$xupdate-&gt;process($document_dom,$xupdate_dom)&quot;</h3>
<p>This function takes two DOM trees as its arguments. It works by updating the first tree according to all XUpdate commands included in the second one. All XUpdate commands must be children of the root element of the second tree and must all belong to XUpdate namespace &quot;http://www.xmldb.org/xupdate&quot;. The namespace URI may be changed with set_namespace method.</p> <h3>&quot;$xupdate-&gt;set_namespace($URI)&quot;</h3>
<p>You may use this method to change the namespace of XUpdate elements. The default namespace is &quot;http://www.xmldb.org/xupdate&quot;.</p> <h3>&quot;$xupdate-&gt;namespace()&quot;</h3>
<p>Returns XUpdate namespace URI used by XUpdate processor to identify XUpdate commands.</p> <h3>EXPORT</h3>
<p>None.</p> <h2>DIFFERENCES BETWEEN 0.2.x and 0.3.x</h2>
<p>In 0.3.x different implementation of XUpdate variables is used. Now variables contain the actual objects resulting from an XPath query, and not their textual content as in versions 0.2.x of XML::XUpdate::LibXML.</p>
<p>Also, value-of instruction results in copies of the actual objects it selects rather than their textual content as in 0.2.x.</p>
<p>I hope the new implementation is more conformant with the (not very clear) XUpdate Working Draft and therefore more compatible with other XUpdate implementations.</p> <h2>DIFFERENCES BETWEEN 0.3.x and 0.4.x</h2>
<p>Commands are applied to all nodes of the select nodeset, not just the first one.</p> <h2>DIFFERENCES BETWEEN 0.4.x and 0.5.x</h2>
<p>XML::LibXML::XPathContext is used for variable code providing more flexible and powerfull implementation. New and hopefully correct implementation of the problematic child attribute of update command has been introduced.</p>
<p>Support for registrering namespace prefix with the XPath engine (allows binding document's default namespace to a prefix).</p>
<p>Several bug fixes.</p> <h2>DIFFERENCES BETWEEN 0.5.x and 0.6.x</h2>
<p>xu:if command implementation contributed by Amir Guindehi.</p> <h2>AUTHOR</h2>
<p>Petr Pajas, pajas@matfyz.cz</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2005 Petr Pajas, All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::LibXML XML::LibXML::XPathContext</p>
