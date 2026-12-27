---
title: "XML::LibXML::DocumentFragment(3)"
name: "xml-libxml-documentfragment"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-documentfragment/"
description: "XML::LibXML::DocumentFragment – XML::LibXML's DOM L2 Document Fragment Implementation"
---

<p>XML::LibXML::DocumentFragment – XML::LibXML's DOM L2 Document Fragment Implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::LibXML;</code></pre><h2>DESCRIPTION</h2>
<p>This class is a helper class as described in the DOM Level 2 Specification. It is implemented as a node without name. All adding, inserting or replacing functions are aware of document fragments now.</p>
<p>As well <i>all</i> unbound nodes (all nodes that do not belong to any document sub-tree) are implicit members of document fragments.</p> <h2>AUTHORS</h2>
<p>Matt Sergeant, Christian Glahn, Petr Pajas</p> <h2>VERSION</h2>
<p>2.0207</p> <h2>COPYRIGHT</h2>
<p>2001-2007, AxKit.com Ltd.</p>
<p>2002-2006, Christian Glahn.</p>
<p>2006-2009, Petr Pajas.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
