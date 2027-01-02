---
title: "MKDoc::XML::TreePrinter(3)"
name: "mkdoc-xml-treeprinter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mkdoc-xml-treeprinter/"
description: "MKDoc::XML::TreePrinter – Builds XML data from a parsed tree"
---

<p>MKDoc::XML::TreePrinter – Builds XML data from a parsed tree</p> <h2>SYNOPSIS</h2>
<pre><code>  my $xml_data = MKDoc::XML::TreePrinter-&gt;process_data (@top_nodes);</code></pre><h2>SUMMARY</h2>
<p>MKDoc::XML::TreePrinter takes trees which are produced by MKDoc::XML::TreeBuilder to turn a parsed tree back into XML data. This means you can parse some stuff using MKDoc::TreeBuilder, fiddle around with the tree, and then get the result back as XML data.</p> <h2>AUTHOR</h2>
<p>Copyright 2003 - MKDoc Holdings Ltd.</p>
<p>Author: Jean-Michel Hiver</p>
<p>This module is free software and is distributed under the same license as Perl itself. Use it at your own risk.</p> <h2>SEE ALSO</h2>
<p>MKDoc::XML::TreeBuilder</p>
