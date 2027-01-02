---
title: "LaTeXML::Common::XML(3)"
name: "latexml-common-xml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-common-xml/"
description: "\"LaTeXML::Common::XML\" – XML utilities"
---

<p>&quot;LaTeXML::Common::XML&quot; – XML utilities</p> <h2>DESCRIPTION</h2>
<p>This module provides utilities for accessing XML, along with some patches to XML::LibXML.</p>
<dl> 
<dt>element_nodes($node)</dt> 
<dd>Returns a list of the element children of $node.</dd> 
<dt>text_in_node($node)</dt> 
<dd>Returns the string combining the text nodes within $node.</dd> 
<dt>isTeXtNode($node)</dt> 
<dd>Checks whether $node is a text node.</dd> 
<dt>isElementNode($node)</dt> 
<dd>Checks whether $node is a element node.</dd> 
<dt>&quot;isChild($child,$parent)&quot;</dt> 
<dd>Checks whether $child is a child of $parent.</dd> 
<dt>&quot;isDecscendant($child,$parent)&quot;</dt> 
<dd>Checks whether $child is a descendant of $parent.</dd> 
<dt>&quot;isDecscendantOrSelf($child,$parent)&quot;</dt> 
<dd>Checks whether $child is a descendant of, or the same as, $parent.</dd> 
<dt>&quot;new_node($nsURI,$tag,$children,%attributes)&quot;</dt> 
<dd>Creates a new element node with tag $tag (in the namespace $nsURI), with the children in the array ref $children (if any) and assigning the given attributes.</dd> 
<dt>&quot;append_nodes($node,@children)&quot;</dt> 
<dd>Appends the given children to $node.</dd> 
<dt>clear_node($node)</dt> 
<dd>Removes all element and text children from $node.</dd> 
<dt>maybe_clone($node)</dt> 
<dd>Clones $node if it has a parent, otherwise returns it.</dd> 
<dt>&quot;copy_attributes($to,$from)&quot;</dt> 
<dd>Copy all attributes from $from to $to.</dd> 
<dt>&quot;rename_attribute($node,$from,$to)&quot;</dt> 
<dd>Rename the attribute $from to $to on the node $node.</dd> 
<dt>&quot;remove_attr($node,@attr)&quot;</dt> 
<dd>Remove the given attributes from $node.</dd> 
<dt>&quot;get_attr($node,@attr)&quot;</dt> 
<dd>Returns the list of values for the given attributes on $node</dd> 
<dt>initialize_catalogs()</dt> 
<dd>Initialize XML::LibXML to recognize the catalogs given in LaTeXML.catalogs.</dd> 
<dt>&quot;set_RDFa_prefixes($document,$map)&quot;</dt> 
<dd>This method scans the document's RDFa attributes, extracting the prefixes used. These prefixes are then filtered through a $map of known RDFa prefixes and the ones allowed are declared globally for the document via the &quot;prefix&quot; attribute of its root element.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;, Deyan Ginev &lt;deyan.ginev@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
