---
title: "XML::Filter::XSLT(3)"
name: "xml-filter-xslt"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-filter-xslt/"
description: "XML::Filter::XSLT – XSLT as a SAX Filter"
---

<p>XML::Filter::XSLT – XSLT as a SAX Filter</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SAX::ParserFactory;
  use XML::Filter::XSLT;
  use XML::SAX::Writer;
  my $writer = XML::SAX::Writer-&gt;new();
  my $filter = XML::Filter::XSLT-&gt;new(Handler =&gt; $writer);
  my $parser = XML::SAX::ParserFactory-&gt;parser(
                  Handler =&gt; $filter);
  $filter-&gt;set_stylesheet_uri("foo.xsl");
  $parser-&gt;parse_uri("foo.xml");</code></pre>
