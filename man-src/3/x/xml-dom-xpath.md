---
title: "XML::DOM::XPath(3)"
name: "xml-dom-xpath"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-dom-xpath/"
description: "XML::DOM::XPath – Perl extension to add XPath support to XML::DOM, using XML::XPath engine"
---

<p>XML::DOM::XPath – Perl extension to add XPath support to XML::DOM, using XML::XPath engine</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::DOM::XPath;
  my $parser= XML::DOM::Parser-&gt;new();
  my $doc = $parser-&gt;parsefile ("file.xml");
  # print all HREF attributes of all CODEBASE elements
  # compare with the XML::DOM version to see how much easier it is to use
  my @nodes = $doc-&gt;findnodes( '//CODEBASE[@HREF]/@HREF');
  print $_-&gt;getValue, "\n" foreach (@nodes);</code></pre><h2>DESCRIPTION</h2>
<p>XML::DOM::XPath allows you to use XML::XPath methods to query a DOM. This is often much easier than relying only on getElementsByTagName.</p>
<p>It lets you use all of the XML::DOM methods.</p> <h2>METHODS</h2>
<p>Those methods can be applied to a whole dom object or to a node.</p> <h3>findnodes($path)</h3>
<p>return a list of nodes found by $path.</p> <h3>findnodes_as_string($path)</h3>
<p>return the nodes found reproduced as XML. The result is not guaranteed to be valid XML though.</p> <h3>findvalue($path)</h3>
<p>return the concatenation of the text content of the result nodes</p> <h3>exists($path)</h3>
<p>return true if the given path exists.</p> <h3>matches($path)</h3>
<p>return true if the node matches the path.</p> <h2>SEE ALSO</h2>
<pre>  XML::DOM
  XML::XPathEngine
</pre> <h2>AUTHOR</h2>
<p>Michel Rodriguez, mirod@cpan.org</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003 by Michel Rodriguez</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
