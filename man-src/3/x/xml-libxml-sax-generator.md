---
title: "XML::LibXML::SAX::Generator(3)"
name: "xml-libxml-sax-generator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-sax-generator/"
description: "XML::LibXML::SAX::Generator – Generate SAX events from a LibXML tree"
---

<p>XML::LibXML::SAX::Generator – Generate SAX events from a LibXML tree</p> <h2>SYNOPSIS</h2>
<pre><code>  my $handler = MySAXHandler-&gt;new();
  my $generator = XML::LibXML::SAX::Generator-&gt;new(Handler =&gt; $handler);
  my $dom = XML::LibXML-&gt;new-&gt;parse_file("foo.xml");
  $generator-&gt;generate($dom);</code></pre><h2>DESCRIPTION</h2>
<p>THIS CLASS IS DEPRECATED! Use XML::LibXML::SAX::Parser instead!</p>
<p>This helper class allows you to generate SAX events from any XML::LibXML node, and all it's sub-nodes. This basically gives you interop from XML::LibXML to other modules that may implement SAX.</p>
<p>It uses SAX2 style, but should be compatible with anything SAX1, by use of stringification overloading.</p>
<p>There is nothing to really know about, beyond the synopsis above, and a general knowledge of how to use SAX, which is beyond the scope here.</p>
