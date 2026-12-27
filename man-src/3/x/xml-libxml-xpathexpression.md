---
title: "XML::LibXML::XPathExpression(3)"
name: "xml-libxml-xpathexpression"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-xpathexpression/"
description: "XML::LibXML::XPathExpression – XML::LibXML::XPathExpression - interface to libxml2 pre-compiled XPath expressions"
---

<p>XML::LibXML::XPathExpression – XML::LibXML::XPathExpression - interface to libxml2 pre-compiled XPath expressions</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;
  my $compiled_xpath = XML::LibXML::XPathExpression-&gt;new('//foo[@bar="baz"][position()&lt;4]');
  # interface from XML::LibXML::Node
  my $result = $node-&gt;find($compiled_xpath);
  my @nodes = $node-&gt;findnodes($compiled_xpath);
  my $value = $node-&gt;findvalue($compiled_xpath);
  # interface from XML::LibXML::XPathContext
  my $result = $xpc-&gt;find($compiled_xpath,$node);
  my @nodes = $xpc-&gt;findnodes($compiled_xpath,$node);
  my $value = $xpc-&gt;findvalue($compiled_xpath,$node);
  $compiled = XML::LibXML::XPathExpression-&gt;new( xpath_string );</code></pre><h2>DESCRIPTION</h2>
<p>This is a perl interface to libxml2's pre-compiled XPath expressions. Pre-compiling an XPath expression can give in some performance benefit if the same XPath query is evaluated many times. &quot;XML::LibXML::XPathExpression&quot; objects can be passed to all &quot;find...&quot; functions &quot;XML::LibXML&quot; that expect an XPath expression.</p>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $compiled = XML::LibXML::XPathExpression-&gt;new( xpath_string );
    </pre> <p>The constructor takes an XPath 1.0 expression as a string and returns an object representing the pre-compiled expressions (the actual data structure is internal to libxml2).</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
