---
title: "Web::Scraper::LibXML(3)"
name: "web-scraper-libxml"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-scraper-libxml/"
description: "Web::Scraper::LibXML – Drop-in replacement for Web::Scraper to use LibXML"
---

<p>Web::Scraper::LibXML – Drop-in replacement for Web::Scraper to use LibXML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Web::Scraper::LibXML;
  # same as Web::Scraper
  my $scraper = scraper { ... };</code></pre><h2>DESCRIPTION</h2>
<p>Web::Scraper::LibXML is a drop-in replacement for Web::Scraper to use the fast libxml-based HTML tree builder, HTML::TreeBuilder::LibXML.</p>
<p>This is almost identical to HTML::TreeBuilder::LibXML's <i>replace_original</i> installer, like:</p>

<pre>  use HTML::TreeBuilder::LibXML;
  HTML::TreeBuilder::LibXML-&gt;replace_original();
  
  use Web::Scraper;
  my $scraper = scraper { ... };
  # this code uses LibXML parser
</pre>
<p>which overrides HTML::TreeBuilder::XPath's <b>new()</b> constructor so that ALL of your code using HTML::TreeBuilder::XPath is switched to the libxml based parser.</p>
<p>This module, instead, gives you more control over which TreeBuilder to use, depending on the site etc.</p> <h2>SEE ALSO</h2>
<p>Web::Scraper HTML::TreeBuilder::LibXML</p>
