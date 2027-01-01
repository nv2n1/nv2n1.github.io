---
title: "XML::XPath::XMLParser(3)"
name: "xml-xpath-xmlparser"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-xpath-xmlparser/"
description: "XML::XPath::XMLParser – The default XML parsing class that produces a node tree"
---

<p>XML::XPath::XMLParser – The default XML parsing class that produces a node tree</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = XML::XPath::XMLParser-&gt;new(
                filename =&gt; $self-&gt;get_filename,
                xml =&gt; $self-&gt;get_xml,
                ioref =&gt; $self-&gt;get_ioref,
                parser =&gt; $self-&gt;get_parser,
            );
    my $root_node = $parser-&gt;parse;</code></pre><h2>DESCRIPTION</h2>
<p>This module generates a node tree for use as the context node for XPath processing. It aims to be a quick parser, nothing fancy, and yet has to store more information than most parsers. To achieve this I've used array refs everywhere - no hashes. I don't have any performance figures for the speedups achieved, so I make no apologies for anyone not used to using arrays instead of hashes. I think they make good sense here where we know the attributes of each type of node.</p> <h2>Node Structure</h2>
<p>All nodes have the same first 2 entries in the array: node_parent and node_pos. The type of the node is determined using the <b>ref()</b> function. The node_parent always contains an entry for the parent of the current node - except for the root node which has undef in there. And node_pos is the position of this node in the array that it is in (think: $node == $node-&gt;[node_parent]-&gt;[node_children]-&gt;[$node-&gt;[node_pos]] )</p>
<p>Nodes are structured as follows:</p> <h3>Root Node</h3>
<p>The root node is just an element node with no parent.</p>

<pre>    [
      undef, # node_parent - check for undef to identify root node
      undef, # node_pos
      undef, # node_prefix
      [ ... ], # node_children (see below)
    ]
</pre> <h3>Element Node</h3>
<pre>    [
      $parent, # node_parent
      &lt;position in current array&gt;, # node_pos
      'xxx', # node_prefix - namespace prefix on this element
      [ ... ], # node_children
      'yyy', # node_name - element tag name
      [ ... ], # node_attribs - attributes on this element
      [ ... ], # node_namespaces - namespaces currently in scope
    ]
</pre> <h3>Attribute Node</h3>
<pre>    [
      $parent, # node_parent - the element node
      &lt;position in current array&gt;, # node_pos
      'xxx', # node_prefix - namespace prefix on this element
      'href', # node_key - attribute name
      'ftp://ftp.com/', # node_value - value in the node
    ]
</pre> <h3>Namespace Nodes</h3>
<p>Each element has an associated set of namespace nodes that are currently in scope. Each namespace node stores a prefix and the expanded name (retrieved from the xmlns:prefix=&quot;...&quot; attribute).</p>

<pre>    [
      $parent,
      &lt;pos&gt;,
      'a', # node_prefix - the namespace as it was written as a prefix
      'http://my.namespace.com', # node_expanded - the expanded name.
    ]
</pre> <h3>Text Nodes</h3>
<pre>    [
      $parent,
      &lt;pos&gt;,
      'This is some text' # node_text - the text in the node
    ]
</pre> <h3>Comment Nodes</h3>
<pre>    [
      $parent,
      &lt;pos&gt;,
      'This is a comment' # node_comment
    ]
</pre> <h3>Processing Instruction Nodes</h3>
<pre>    [
      $parent,
      &lt;pos&gt;,
      'target', # node_target
      'data', # node_data
    ]
</pre> <h2>Usage</h2>
<p>If you feel the need to use this module outside of XML::XPath (for example you might use this module directly so that you can cache parsed trees), you can follow the following API:</p> <h3>new</h3>
<p>The new method takes either no parameters, or any of the following parameters:</p>

<pre>        filename
        xml
        parser
        ioref
</pre>
<p>This uses the familiar hash syntax, so an example might be:</p>

<pre>    use XML::XPath::XMLParser;
    my $parser = XML::XPath::XMLParser-&gt;new(filename =&gt; 'example.xml');
</pre>
<p>The parameters represent a filename, a string containing XML, an XML::Parser instance and an open filehandle ref respectively. You can also set or get all of these properties using the get_ and set_ functions that have the same name as the property: e.g. get_filename, set_ioref, etc.</p> <h3>parse</h3>
<p>The parse method generally takes no parameters, however you are free to pass either an open filehandle reference or an XML string if you so require. The return value is a tree that XML::XPath can use. The parse method will die if there is an error in your XML, so be sure to use perl's exception handling mechanism (eval{};) if you want to avoid this.</p> <h3>parsefile</h3>
<p>The parsefile method is identical to <b>parse()</b> except it expects a single parameter that is a string naming a file to open and parse. Again it returns a tree and also dies if there are XML errors.</p> <h2>NOTICES</h2>
<p>This file is distributed as part of the XML::XPath module, and is copyright 2000 Fastnet Software Ltd. Please see the documentation for the module as a whole for licencing information.</p>
