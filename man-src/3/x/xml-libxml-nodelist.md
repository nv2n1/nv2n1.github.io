---
title: "XML::LibXML::NodeList(3)"
name: "xml-libxml-nodelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-libxml-nodelist/"
description: "XML::LibXML::NodeList – a list of XML document nodes"
---

<p>XML::LibXML::NodeList – a list of XML document nodes</p> <h2>DESCRIPTION</h2>
<p>An XML::LibXML::NodeList object contains an ordered list of nodes, as detailed by the W3C DOM documentation of Node Lists.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $results = $dom-&gt;findnodes('//somepath');
  foreach my $context ($results-&gt;get_nodelist) {
    my $newresults = $context-&gt;findnodes('./other/element');
    ...
  }</code></pre><h2>API</h2> <h3>new(@nodes)</h3>
<p>You will almost never have to create a new NodeList object, as it is all done for you by XPath.</p> <h3><b>get_nodelist()</b></h3>
<p>Returns a list of nodes, the contents of the node list, as a perl list.</p> <h3><b>string_value()</b></h3>
<p>Returns the string-value of the first node in the list. See the XPath specification for what &quot;string-value&quot; means.</p> <h3><b>to_literal()</b></h3>
<p>Returns the concatenation of all the string-values of all the nodes in the list.</p> <h3>to_literal_delimited($separator)</h3>
<p>Returns the concatenation of all the string-values of all the nodes in the list, delimited by the specified separator.</p> <h3><b>to_literal_list()</b></h3>
<p>Returns all the string-values of all the nodes in the list as a perl list.</p> <h3>get_node($pos)</h3>
<p>Returns the node at $pos. The node position in XPath is based at 1, not 0.</p> <h3><b>size()</b></h3>
<p>Returns the number of nodes in the NodeList.</p> <h3><b>pop()</b></h3>
<p>Equivalent to perl's pop function.</p> <h3>push(@nodes)</h3>
<p>Equivalent to perl's push function.</p> <h3>append($nodelist)</h3>
<p>Given a nodelist, appends the list of nodes in $nodelist to the end of the current list.</p> <h3><b>shift()</b></h3>
<p>Equivalent to perl's shift function.</p> <h3>unshift(@nodes)</h3>
<p>Equivalent to perl's unshift function.</p> <h3>prepend($nodelist)</h3>
<p>Given a nodelist, prepends the list of nodes in $nodelist to the front of the current list.</p> <h3>map($coderef)</h3>
<p>Equivalent to perl's map function.</p> <h3>grep($coderef)</h3>
<p>Equivalent to perl's grep function.</p> <h3>sort($coderef)</h3>
<p>Equivalent to perl's sort function.</p>
<p>Caveat: Perl's magic $a and $b variables are not available in $coderef. Instead the two terms are passed to the coderef as arguments.</p> <h3><b>reverse()</b></h3>
<p>Equivalent to perl's reverse function.</p> <h3>foreach($coderef)</h3>
<p>Inspired by perl's foreach loop. Executes the coderef on each item in the list. Similar to &quot;map&quot;, but instead of returning the list of values returned by $coderef, returns the original NodeList.</p> <h3>reduce($coderef, $init)</h3>
<p>Equivalent to List::Util's reduce function. $init is optional and provides an initial value for the reduction.</p>
<p>Caveat: Perl's magic $a and $b variables are not available in $coderef. Instead the two terms are passed to the coderef as arguments.</p>
