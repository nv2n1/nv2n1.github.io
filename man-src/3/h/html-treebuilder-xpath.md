---
title: "HTML::TreeBuilder::XPath(3)"
name: "html-treebuilder-xpath"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-treebuilder-xpath/"
description: "HTML::TreeBuilder::XPath – add XPath support to HTML::TreeBuilder"
---

<p>HTML::TreeBuilder::XPath – add XPath support to HTML::TreeBuilder</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::TreeBuilder::XPath;
  my $tree= HTML::TreeBuilder::XPath-&gt;new;
  $tree-&gt;parse_file( "mypage.html");
  my $nb=$tree-&gt;findvalue( '/html/body//p[@class="section_title"]/span[@class="nb"]');
  my $id=$tree-&gt;findvalue( '/html/body//p[@class="section_title"]/@id');
  my $p= $html-&gt;findnodes( '//p[@id="toto"]')-&gt;[0];
  my $link_texts= $p-&gt;findvalue( './a'); # the texts of all a elements in $p
  $tree-&gt;delete; # to avoid memory leaks, if you parse many HTML documents</code></pre><h2>DESCRIPTION</h2>
<p>This module adds typical XPath methods to HTML::TreeBuilder, to make it easy to query a document.</p> <h2>METHODS</h2>
<p>Extra methods added both to the tree object and to each element:</p> <h3>findnodes ($path)</h3>
<p>Returns a list of nodes found by $path. In scalar context returns an &quot;Tree::XPathEngine::NodeSet&quot; object.</p> <h3>findnodes_as_string ($path)</h3>
<p>Returns the text values of the nodes, as one string.</p> <h3>findnodes_as_strings ($path)</h3>
<p>Returns a list of the values of the result nodes.</p> <h3>findvalue ($path)</h3>
<p>Returns either a &quot;Tree::XPathEngine::Literal&quot;, a &quot;Tree::XPathEngine::Boolean&quot; or a &quot;Tree::XPathEngine::Number&quot; object. If the path returns a NodeSet, $nodeset-&gt;xpath_to_literal is called automatically for you (and thus a &quot;Tree::XPathEngine::Literal&quot; is returned). Note that for each of the objects stringification is overloaded, so you can just print the value found, or manipulate it in the ways you would a normal perl value (e.g. using regular expressions).</p> <h3>findvalues ($path)</h3>
<p>Returns the values of the matching nodes as a list. This is mostly the same as findnodes_as_strings, except that the elements of the list are objects (with overloaded stringification) instead of plain strings.</p> <h3>exists ($path)</h3>
<p>Returns true if the given path exists.</p> <h3>matches($path)</h3>
<p>Returns true if the element matches the path.</p> <h3>find ($path)</h3>
<p>The find function takes an XPath expression (a string) and returns either a Tree::XPathEngine::NodeSet object containing the nodes it found (or empty if no nodes matched the path), or one of XML::XPathEngine::Literal (a string), XML::XPathEngine::Number, or XML::XPathEngine::Boolean. It should always return something - and you can use -&gt;<b>isa()</b> to find out what it returned. If you need to check how many nodes it found you should check $nodeset-&gt;size. See XML::XPathEngine::NodeSet.</p> <h3>as_XML_compact</h3>
<p>HTML::TreeBuilder's &quot;as_XML&quot; output is not really nice to look at, so I added a new method, that can be used as a simple replacement for it. It escapes only the '&lt;', '&gt;' and '&amp;' (plus '&quot;' in attribute values), and wraps CDATA elements in CDATA sections.</p>
<p>Note that the XML is actually not garanteed to be valid at this point. Nothing is done about the encoding of the string. Patches or just ideas of how it could work are welcome.</p> <h3>as_XML_indented</h3>
<p>Same as as_XML, except that the output is indented.</p> <h2>SEE ALSO</h2>
<p>HTML::TreeBuilder</p>
<p>XML::XPathEngine</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/mirod/HTML--TreeBuilder--XPath&gt;</p> <h2>AUTHOR</h2>
<p>Michel Rodriguez, &lt;mirod@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006-2011 by Michel Rodriguez</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
