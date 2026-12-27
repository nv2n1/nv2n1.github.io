---
title: "XML::LibXML::SAX::Builder(3)"
name: "xml-libxml-sax-builder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-sax-builder/"
description: "XML::LibXML::SAX::Builder – Building DOM trees from SAX events."
---

<p>XML::LibXML::SAX::Builder – Building DOM trees from SAX events.</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML::SAX::Builder;
  my $builder = XML::LibXML::SAX::Builder-&gt;new();
  my $gen = XML::Generator::DBI-&gt;new(Handler =&gt; $builder, dbh =&gt; $dbh);
  $gen-&gt;execute("SELECT * FROM Users");
  my $doc = $builder-&gt;result();</code></pre><h2>DESCRIPTION</h2>
<p>This is a SAX handler that generates a DOM tree from SAX events. Usage is as above. Input is accepted from any SAX1 or SAX2 event generator.</p>
<p>Building DOM trees from SAX events is quite easy with XML::LibXML::SAX::Builder. The class is designed as a SAX2 final handler not as a filter!</p>
<p>Since SAX is strictly stream oriented, you should not expect anything to return from a generator. Instead you have to ask the builder instance directly to get the document built. XML::LibXML::SAX::Builder's <b>result()</b> function holds the document generated from the last SAX stream.</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
