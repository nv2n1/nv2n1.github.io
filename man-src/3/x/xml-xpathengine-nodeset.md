---
title: "XML::XPathEngine::NodeSet(3)"
name: "xml-xpathengine-nodeset"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpathengine-nodeset/"
description: "XML::XPathEngine::NodeSet – a list of XML document nodes"
---

<p>XML::XPathEngine::NodeSet – a list of XML document nodes</p> <h2>DESCRIPTION</h2>
<p>An XML::XPathEngine::NodeSet object contains an ordered list of nodes. The nodes each take the same format as described in XML::XPathEngine::XMLParser.</p> <h2>SYNOPSIS</h2>
<pre><code>        my $results = $xp-&gt;find('//someelement');
        if (!$results-&gt;isa('XML::XPathEngine::NodeSet')) {
                print "Found $results\n";
                exit;
        }
        foreach my $context ($results-&gt;get_nodelist) {
                my $newresults = $xp-&gt;find('./other/element', $context);
                ...
        }</code></pre><h2>API</h2> <h3><b>new()</b></h3>
<p>You will almost never have to create a new NodeSet object, as it is all done for you by XPath.</p> <h3><b>get_nodelist()</b></h3>
<p>Returns a list of nodes. See XML::XPathEngine::XMLParser for the format of the nodes.</p> <h3><b>string_value()</b></h3>
<p>Returns the string-value of the first node in the list. See the XPath specification for what &quot;string-value&quot; means.</p> <h3><b>string_values()</b></h3>
<p>Returns a list of the string-values of all the nodes in the list.</p> <h3><b>to_literal()</b></h3>
<p>Returns the concatenation of all the string-values of all the nodes in the list.</p> <h3>get_node($pos)</h3>
<p>Returns the node at $pos. The node position in XPath is based at 1, not 0.</p> <h3><b>size()</b></h3>
<p>Returns the number of nodes in the NodeSet.</p> <h3><b>pop()</b></h3>
<p>Equivalent to perl's pop function.</p> <h3>push(@nodes)</h3>
<p>Equivalent to perl's push function.</p> <h3>append($nodeset)</h3>
<p>Given a nodeset, appends the list of nodes in $nodeset to the end of the current list.</p> <h3><b>shift()</b></h3>
<p>Equivalent to perl's shift function.</p> <h3>unshift(@nodes)</h3>
<p>Equivalent to perl's unshift function.</p> <h3>prepend($nodeset)</h3>
<p>Given a nodeset, prepends the list of nodes in $nodeset to the front of the current list.</p>
