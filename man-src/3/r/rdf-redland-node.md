---
title: "RDF::Redland::Node(3)"
name: "rdf-redland-node"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-node/"
description: "RDF::Redland::Node – Redland RDF Node (RDF Resource, Property, Literal) Class"
---

<p>RDF::Redland::Node – Redland RDF Node (RDF Resource, Property, Literal) Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  my $node1=new RDF::Redland::Node("Hello, World!");
  my $node2=new RDF::Redland::Node($uri); # $uri is an RDF::Redland::URI
  my $node3=$node2-&gt;clone;
  my $node4=new RDF::Redland::URINode("http://example.com/");
  my $node5=new RDF::Redland::LiteralNode("Hello, World!");
  my $node6=new RDF::Redland::XMLLiteral("&lt;tag&gt;content&lt;/tag&gt;");
  my $node7=new RDF::Redland::BlankNode("genid1");
  # alternate more verbose ways:
  my $node4=RDF::Redland::Node-&gt;new_from_uri("http://example.com/");
  my $node5=RDF::Redland::Node-&gt;new_literal("Hello, World!");
  my $node6=RDF::Redland::Node-&gt;new_xml_literal("&lt;tag&gt;content&lt;/tag&gt;");
  my $node7=RDF::Redland::Node-&gt;new_from_blank_identifier("genid1");
  ...
  print $node4-&gt;uri-&gt;as_string,"\n";  # Using RDF::Redland::URI::as_string
  print $node5-&gt;literal_value_as_latin1,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class represents RDF URIs, literals and blank nodes in the RDF graph.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new [STRING | URI | NODE]</dt> 
<dd>Create a new URI node, literal node or copy an existing node. <p>If a literal <i>STRING</i> is given, make a plain literal node. If a the argument is of type <i>URI</i> (perl URI or RDF::Redland::URI), make a resource node.</p> <p>Otherwise if the argument is an RDF::Redland::Node <i>NODE</i>, copy it.</p> </dd> 
<dt>new_from_uri URI</dt> 
<dd>Create a new URI node. <i>URI</i> can be either a RDF::Redland::URI object, a perl URI class or a literal string. <p>An alternative is:</p>  <pre>  new RDF::Redland::URINode(&quot;http://example.org/&quot;);
    </pre> </dd> 
<dt>new_literal STRING [DATATYPE [XML_LANGUAGE]]</dt> 
<dd>Create a new literal node for a literal value <i>STRING</i>. Optional datatype URI <i>DATATYPE</i> (RDF::Redland::URI, perl URI or string) and language (xml:lang attribute) <i>XML_LANGUAGE</i> may also be given. <p>An alternative is:</p>  <pre>   new RDF::Redland::LiteralNode(&quot;Hello, World!&quot;);
   new RDF::Redland::LiteralNode(&quot;Bonjour monde!&quot;, undef, &quot;fr&quot;);
    </pre> </dd> 
<dt>new_xml_literal STRING</dt> 
<dd>Create a new XML datatyped literal node for the XML in <i>STRING</i>. <p>An alternative is:</p>  <pre>  new RDF::Redland::XMLLiteral(&quot;&lt;tag&gt;content&lt;/tag&gt;&quot;);
    </pre> </dd> 
<dt>new_from_blank_identifier IDENTIFIER</dt> 
<dd>Create a new blank node with blank node identifier <i>IDENTIFIER</i>. <p>An alternative is:</p>  <pre>  new RDF::Redland::BlankNode(&quot;id&quot;);
    </pre> </dd> 
<dt>clone</dt> 
<dd>Copy a RDF::Redland::Node.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>uri</dt> 
<dd>Get the current URI of the node as an RDF::Redland::URI object.</dd> 
<dt>blank_identifier</dt> 
<dd>Get the current blank identifier of the node</dd> 
<dt>type</dt> 
<dd>Get the node type. It is recommended to use the is_resource, is_literal or is_blank methods in preference to this (both simpler and quicker). <p>The current list of types that are supported are:</p>  <pre>  $RDF::Redland::Node::Type_Resource
  $RDF::Redland::Node::Type_Literal
  $RDF::Redland::Node::Type_Blank
    </pre> <p>Example:</p>  <pre>  if ($node-&gt;type == $RDF::Redland::Node::Type_Resource) {
    print &quot;Node is a resource with URI &quot;, $node-&gt;uri-&gt;as_string, &quot;\n&quot;;
  } else {
    ...
  }
    </pre> </dd> 
<dt>is_resource</dt> 
<dd>Return true if node is a resource (with a URI)</dd> 
<dt>is_literal</dt> 
<dd>Return true if node is a literal</dd> 
<dt>is_blank</dt> 
<dd>Return true if node is a blank nodeID</dd> 
<dt>literal_value</dt> 
<dd>Get the node literal value string as UTF-8 (when the node is of type $RDF::Redland::Node::Type_Literal)</dd> 
<dt>literal_value_as_latin1</dt> 
<dd>Get the node literal value string converted from UTF-8 to ISO Latin-1 (when the node is of type $RDF::Redland::Node::Type_Literal)</dd> 
<dt>literal_value_language</dt> 
<dd>Get the node literal XML language (when the node is of type $RDF::Redland::Node::Type_Literal) or undef if not present.</dd> 
<dt>literal_value_is_wf_xml</dt> 
<dd>Return non 0 if the literal string is well formed XML (when the node is of type $RDF::Redland::Node::Type_Literal).</dd> 
<dt>literal_datatype</dt> 
<dd>Return the RDF::Redland::URI of the literal datatype or undef if it is not a datatype.</dd> 
<dt>as_string</dt> 
<dd>Return the RDF::Redland::Node formatted as a string (UTF-8 encoded).</dd> 
<dt>equals NODE</dt> 
<dd>Return non zero if this node is equal to NODE</dd>
</dl> <h2>OLDER METHODS</h2>
<dl> 
<dt>new_from_literal STRING XML_LANGUAGE IS_WF</dt> 
<dd>Create a new RDF::Redland::Node object for a literal value <i>STRING</i> with XML language (xml:lang attribute) <i>XML_LANGUAGE</i> and if content is well formed XML, when <i>IS_WF</i> is non 0. <i>XML_LANGUAGE</i> is optional can can be set to undef. <p>This method remains but using new_literal is preferred. Instead, for plain literals use:</p>  <pre>  $node=new RDF::Redland::Node(&quot;blah&quot;)
    </pre> </dd> 
<dt>new_from_typed_literal STRING [DATATYPE [XML_LANGUAGE]]</dt> 
<dd>Renamed to new_literal with same arguments.</dd> 
<dt>new_from_uri_string URI_STRING</dt> 
<dd>Create a new RDF::Redland::Node object for a resource with URI <i>URI_STRING</i>. It is equivalent to use the shorter:  <pre>  $a=new RDF::Redland::Node-&gt;new_from_uri($uri_string)
    </pre> </dd> 
<dt>new_from_node NODE</dt> 
<dd>Create a new RDF::Redland::Node object from existing RDF::Redland::Node <i>NODE</i> (copy constructor). It is equivalent to use:  <pre>  $new_node=$old_node-&gt;clone
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Statement</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
