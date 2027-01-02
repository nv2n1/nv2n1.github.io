---
title: "XML::CompactTree(3)"
name: "xml-compacttree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compacttree/"
description: "XML::CompactTree – builder of compact tree structures from XML documents"
---

<p>XML::CompactTree – builder of compact tree structures from XML documents</p> <h2>VERSION</h2>
<p>Version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use XML::CompactTree;
    use XML::LibXML::Reader;
    my $reader = XML::LibXML::Reader-&gt;new(location =&gt; $url);
    ...
    my $tree = XML::CompactTree::readSubtreeToPerl($reader);
    ...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions that use XML::LibXML::Reader to parse an XML document into a parse tree formed of nested arrays (and hashes).</p>
<p>It aims to be fast in doing that and to presreve all relevant information from the XML (including namespaces, document order, mixed content, etc.). It sacrifices user friendliness for speed.</p>
<p>IMPORTANT: There is an even more efficient XS implementation of this module called XML::CompactTree::XS with 100% equivalent functionality.</p> <h2>PURPOSE</h2>
<p>I wrote this module because I noticed that repeated calls to methods implemented in C (XS) were very expensive in Perl.</p>
<p>Therefore traversing a large DOM tree using XML::LibXML or iterating over an XML stream using XML::LibXML::Reader was much slower than traversing similarly large and structured native Perl data structures.</p>
<p>This module allows the user to build a document parse tree consisting of native Perl data structures (arrays and optionally hashes) using XML::LibXML::Reader with minimal number of XS calls.</p>
<p>(Note that there XML::CompactTree::XS is 100% equivalent of this module that manages the same with just one XS call.)</p>
<p>It does not provide full DOM navigation but attempts to provide maximum amount of information. Its memory footprint should be somewhat smaller than that of a corresponding XML::LibXML DOM tree.</p> <h2>EXPORT</h2>
<p>By default, the following constants are exported (&quot;:flags&quot; export tag) to be used as flags for the tree builder:</p>

<pre>   XCT_IGNORE_WS
   XCT_IGNORE_SIGNIFICANT_WS
   XCT_IGNORE_PROCESSING_INSTRUCTIONS
   XCT_IGNORE_COMMENTS
   XCT_USE_QNAMES           /* not yet implemented */
   XCT_KEEP_NS_DECLS
   XCT_TEXT_AS_STRING       /* not yet implemented */
   XCT_ATTRIBUTE_ARRAY
   XCT_PRESERVE_PARENT      /* not yet implemented */
   XCT_MERGE_TEXT_NODES     /* not yet implemented */
   XCT_DOCUMENT_ROOT
</pre> <h2>FUNCTIONS</h2> <h3>readSubtreeToPerl( $reader, $flags, \my %ns )</h3>
<p>Uses a given XML::LibXML::Reader parser objects to parse a subtree at the current reader position to build a tree formed of nested arrays (see &quot;OUTPUT FORMAT&quot;).</p>
<dl> 
<dt>reader</dt> 
<dd>A XML::LibXML::Reader object to use as the reader. While building the tree, the reader moves to the next node on the current or higher level.</dd> 
<dt>flags</dt> 
<dd>An integer consisting of 1 bit flags (see constants in the EXPORT section). Use binary or (|) to combine individual flags. <p>The following flags are NOT implemented yet:</p>  <pre>   XCT_USE_QNAMES, XCT_TEXT_AS_STRING, XCT_PRESERVE_PARENT, XCT_MERGE_TEXT_NODES
    </pre> </dd> 
<dt>ns</dt> 
<dd>You may pass an empty hash reference that will be populated by a namespace_uri to namespace_index map, that can be used to decode namespace indexes in the resulting data structure (see OUTPUT FORMAT).</dd>
</dl> <h3>readLevelToPerl( $reader, $flags, $ns )</h3>
<p>Like &quot;readSubtreeToPerl&quot;, but reads the subtree at the current reader position and all its following siblings. It returns an array reference of representations of these subtrees as in the format described in &quot;OUTPUT FORMAT&quot;.</p> <h2>OUTPUT FORMAT</h2>
<p>The result of parsing a subtree is a Perl array reference $node contains a node type followed by node data whose interpretation on further positions in $node depends on the node type, as described below:</p> <h3>Any Node</h3>
<dl> 
<dt>•</dt> 
<dd>$node-&gt;[0] is an integer representing the node type. Use XML::LibXML::Reader node-tye constants, e.g. XML_READER_TYPE_ELEMENT for an element node, XML_READER_TYPE_TEXT for text node, etc.</dd>
</dl> <h3>Document or Document Fragment Nodes</h3>
<ul> <li>$node-&gt;[1] contains the document encoding</li> <li>$node-&gt;[2] is an array reference containing similar represention of all the child nodes of the document (fragment).</li>
</ul>
<p>Note: XML::LibXML::Reader does not document node by default, which means that calling readSubtreeToPerl on a reader object in its initial state only parses the first node in the document (which can be the root element, but also a comment or a processing instruction). Use XCT_DOCUMENT_ROOT flag to force creating a document node in such case.</p> <h3>Element nodes</h3>
<ul> <li>$node-&gt;[1] is the local name (UTF-8 encoded character string)</li> <li>$node-&gt;[2] is the namespace index (see NAMESPACES below)</li> <li>$node-&gt;[3] is undef if the element has no attributes. Otherwise if XCT_ATTRIBUTE_ARRAY flag was used, $node-&gt;[3] is an array reference of the form &quot;[ name1, value1, name2, value2, ....]&quot; of attribute names and corresponding values. If XCT_ATTRIBUTE_ARRAY flag was not used, then $node-&gt;[3] is a hash reference mapping attribute names to the corresponding attribute values &quot;{ name1=&quot;value1, name2=&gt;value2...}&gt; <p>The flag XCT_KEEP_NS_DECLS controls whether namespace declarations (xmlns=... or xmlns:prefix=...) are included along with normal attributes or not.</p> <p>Note: there is no support for namespaced attributes yet, but the attribute names are stored as QNames, so one can always use XCT_KEEP_NS_DECLS to keep track of namespace prefix declarations and do the resolving manually. Support for namespaced attributes is planned.</p> </li> <li>If XTC_LINE_NUMBERS flag was used, $node-&gt;[4] contains the line number of the element and $node-&gt;[5] contains an array reference containing similar representions of the child nodes of the current node.</li> <li>If XTC_LINE_NUMBERS flag was NOT used, $node-&gt;[4] contains an array reference of similar representations of the child nodes of the current node.</li>
</ul> <h3>Text, CDATA, Comment and White-Space Nodes</h3>
<dl> 
<dt>•</dt> 
<dd>$node-&gt;[1] contains the node value (UTF-8 encoded character string)</dd>
</dl> <h3>Unparsed Entity, Processing-Instruction, and Notation Nodes</h3>
<ul> <li>$node-&gt;[1] contains the local name (there is no support for namespaces on these types of nodes yet)</li> <li>$node-&gt;[2] contains the node value</li>
</ul> <h3>Skipping Less-Significant Nodes</h3>
<p>White-space (non-significant or significant), processing-instruction and comment nodes can be completely skipped, using the following flags:</p>

<pre>   XCT_IGNORE_WS
   XCT_IGNORE_SIGNIFICANT_WS
   XCT_IGNORE_PROCESSING_INSTRUCTIONS
   XCT_IGNORE_COMMENTS
</pre> <h2>NAMESPACES</h2>
<p>Namespaces of element nodes are stored in the element node as an integer. 0 always represents nodes without namespace, all other namespaces are assigned unique numbers in an increasing order as they appear. You can pass an empty hash reference to the parsing functions to obtain the mapping.</p> <h3>Example</h3>
<pre>  use XML::CompactTree;
  use XML::LibXML::Reader;
  my $reader = XML::LibXML::Reader-&gt;new(location =&gt; $ARGV[0]);
  my %ns;
  my $data = XML::CompactTree::readSubtreeToPerl( $reader, XCT_DOCUMENT_ROOT, \%ns );
  $ns_map[$ns{$_}]=$_ for keys %ns;
  my @nodes = ($data);
  while (@nodes) {
    my $node = shift @nodes;
    my $type = $node-&gt;[0];
    if ($type == XML_READER_TYPE_ELEMENT) {
      print &quot;element $node-&gt;[1] is from ns $node-&gt;[2] '$ns_map[$node-&gt;[2]]'\n&quot;;
      push @nodes, @{$node-&gt;[4]}; # queue children
    } elsif ($type == XML_READER_TYPE_DOCUMENT) {
      push @nodes, @{$node-&gt;[2]}; # queue children
    }
  }
</pre> <h2>PLANNED FEATURES</h2>
<p>Planned flags:</p>

<pre>   XCT_USE_QNAMES - use QNames instead of local names for all nodes
   XCT_TEXT_AS_STRING - put text nodes into the tree as plain scalars
   XCT_PRESERVE_PARENT - add a slot with a weak reference to the parent node
   XCT_MERGE_TEXT_NODES - merge adjacent text/cdata nodes together
</pre>
<p>Features: allow blessing the array refs to default or user-specified classes; the default classes would provide a very small subset of DOM methods to retrieve node information, manipulate the tree, and possibly serialize the parse tree back to XML.</p> <h2>AUTHOR</h2>
<p>Petr Pajas, &quot;&lt;pajas@matfyz.cz&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-xml-compacttree-xs@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=XML-CompactTree-XS&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2009 Petr Pajas, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<pre>  XML::CompactTree::XS
  XML::LibXML::Reader
</pre>
