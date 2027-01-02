---
title: "AnyEvent::XMPP::Node(3)"
name: "anyevent-xmpp-node"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-node/"
description: "AnyEvent::XMPP::Node – XML node tree helper for the parser."
---

<p>AnyEvent::XMPP::Node – XML node tree helper for the parser.</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Node;
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This class represens a XML node. AnyEvent::XMPP should usually not require messing with the parse tree, but sometimes it is neccessary.</p>
<p>If you experience any need for messing with these and feel AnyEvent::XMPP should rather take care of it drop me a mail, feature request or most preferably a patch!</p>
<p>Every AnyEvent::XMPP::Node has a namespace, attributes, text and child nodes.</p>
<p>You can access these with the following methods:</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ($ns, </b><b>$el</b><b>, </b><b>$attrs</b><b>, </b><b>$parser</b><b>)</b></dt> 
<dd>Creates a new AnyEvent::XMPP::Node object with the node tag name $el in the namespace URI $ns and the attributes $attrs. The $parser must be the instance of &quot;AnyEvent::XMPP::Parser&quot; which generated this node.</dd> 
<dt><b>name</b></dt> 
<dd>The tag name of this node.</dd> 
<dt><b>namespace</b></dt> 
<dd>Returns the namespace URI of this node.</dd> 
<dt><b>eq ($namespace_or_alias, </b><b>$name</b><b>) or eq ($node)</b></dt> 
<dd>Returns true whether the current element matches the tag name $name in the namespaces pointed at by $namespace_or_alias. <p>You can either pass an alias that was defined in AnyEvent::XMPP::Namespaces or pass an namespace URI in $namespace_or_alias. If no alias with the name $namespace_or_alias was found in AnyEvent::XMPP::Namespaces it will be interpreted as namespace URI.</p> <p>The first argument to eq can also be another AnyEvent::XMPP::Node instance.</p> </dd> 
<dt><b>eq_ns ($namespace_or_alias) or eq_ns ($node)</b></dt> 
<dd>This method return true if the namespace of this instance of AnyEvent::XMPP::Node matches the namespace described by $namespace_or_alias or the namespace of the $node which has to be another AnyEvent::XMPP::Node instance. <p>See &quot;eq&quot; for the meaning of $namespace_or_alias.</p> </dd> 
<dt><b>attr ($name)</b></dt> 
<dd>Returns the contents of the $name attribute.</dd> 
<dt><b>add_node ($node)</b></dt> 
<dd>Adds a sub-node to the current node.</dd> 
<dt><b>nodes</b></dt> 
<dd>Returns a list of sub nodes.</dd> 
<dt><b>add_text ($string)</b></dt> 
<dd>Adds character data to the current node.</dd> 
<dt><b>text</b></dt> 
<dd>Returns the text for this node.</dd> 
<dt><b>find_all (@path)</b></dt> 
<dd>This method does a recursive descent through the sub-nodes and fetches all nodes that match the last element of @path. <p>The elements of @path consist of a array reference to an array with two elements: the namespace key known by the $parser and the tagname we search for.</p> </dd> 
<dt><b>write_on ($writer)</b></dt> 
<dd>This writes the current node out to the AnyEvent::XMPP::Writer object in $writer.</dd> 
<dt><b>as_string ()</b></dt> 
<dd>This method returns the original character representation of this XML element (and it's children nodes). Please note that the string is a unicode string, meaning: to get octets use:  <pre>   my $octets = encode ('UTF-8', $node-&gt;as_string);
    </pre> <p>Now you can roll stunts like this:</p>  <pre>   my $libxml = XML::LibXML-&gt;new;
   my $doc    = $libxml-&gt;parse_string (encode ('UTF-8', $node-&gt;as_string ()));
    </pre> <p>(You can use your favorite XML parser :)</p> </dd> 
<dt><b>append_raw ($string)</b></dt> 
<dd>This method is called by the parser to store original strings of this element.</dd> 
<dt><b>to_sax_events ($handler)</b></dt> 
<dd>This method takes anything that can receive SAX events. See also XML::GDOME::SAX::Builder or XML::Handler::BuildDOM or XML::LibXML::SAX::Builder. <p>With this you can convert this node to any DOM level 2 structure you want:</p>  <pre>   my $builder = XML::LibXML::SAX::Builder-&gt;new;
   $node-&gt;to_sax_events ($builder);
   my $dom = $builder-&gt;result;
   print &quot;Canonized: &quot; . $dom-&gt;toStringC14N . &quot;\n&quot;;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
