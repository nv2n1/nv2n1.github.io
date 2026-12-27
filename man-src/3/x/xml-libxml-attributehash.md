---
title: "XML::LibXML::AttributeHash(3)"
name: "xml-libxml-attributehash"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-attributehash/"
description: "XML::LibXML::AttributeHash – tie an XML::LibXML::Element to a hash to access its attributes"
---

<p>XML::LibXML::AttributeHash – tie an XML::LibXML::Element to a hash to access its attributes</p> <h2>SYNOPSIS</h2>
<pre><code> tie my %hash, 'XML::LibXML::AttributeHash', $element;
 $hash{'href'} = 'http://example.com/';
 print $element-&gt;getAttribute('href') . "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class allows an element's attributes to be accessed as if they were a plain old Perl hash. Attribute names become hash keys. Namespaced attributes are keyed using Clark notation.</p>

<pre> my $XLINK = 'http://www.w3.org/1999/xlink';
 tie my %hash, 'XML::LibXML::AttributeHash', $element;
 $hash{&quot;{$XLINK}href&quot;} = 'http://localhost/';
 print $element-&gt;getAttributeNS($XLINK, 'href') . &quot;\n&quot;;
</pre>
<p>There is rarely any need to use XML::LibXML::AttributeHash directly. In general, it is possible to take advantage of XML::LibXML::Element's overloading. The example in the SYNOPSIS could have been written:</p>

<pre> $element-&gt;{'href'} = 'http://example.com/';
 print $element-&gt;getAttribute('href') . &quot;\n&quot;;
</pre>
<p>The tie interface allows the passing of additional arguments to XML::LibXML::AttributeHash:</p>

<pre> tie my %hash, 'XML::LibXML::AttributeHash', $element, %args;
</pre>
<p>Currently only one argument is supported, the boolean &quot;weaken&quot; which (if true) indicates that the tied object's reference to the element should be a weak reference. This is used by XML::LibXML::Element's overloading. The &quot;weaken&quot; argument is ignored if you don't have a working Scalar::Util::weaken.</p>
