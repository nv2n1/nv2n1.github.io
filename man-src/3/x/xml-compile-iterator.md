---
title: "XML::Compile::Iterator(3)"
name: "xml-compile-iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-iterator/"
description: "XML::Compile::Iterator – reduce view on a node tree"
---

<p>XML::Compile::Iterator – reduce view on a node tree</p>  <h2>DESCRIPTION</h2>
<p>It would have been nice to be able to use XML::LibXML::Iterator, but on the moment of this writing, that module is not maintained. Besides, this implementation of the iterator is more specific for our purpose. The main user for this object currently is XML::Compile::Translate.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>descend</b>( [$node, [$path, [$filter]]] )</dt> 
<dd>The $node is a child of the node handled by the iterator where this method is called upon. Without explicit $node, the current node is used. Returned is a new XML::Compile::Iterator object. The new iterator will use the same $filter as the parent iterator by default. The internal administered path with be extended with the $path.</dd> 
<dt>XML::Compile::Iterator-&gt;<b>new</b>($node, $path, $filter,)</dt> 
<dd>The $node is a XML::LibXML::Node object, of which the direct children are inspected. <p>The $filter a CODE reference which is called for each child node. The only parameter is the parent $node, and then it must return either true or false. In case of true, the node is selected. The FILTERS is applied to all children of the $node once, when the first child is requested by the program.</p> </dd>
</dl> <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>filter</b>()</dt> 
<dd>Returns the CODE reference which is used to select the nodes.</dd> 
<dt>$obj-&gt;<b>node</b>()</dt> 
<dd>Returns the XML::LibXML::Node node of which the children are walked through.</dd> 
<dt>$obj-&gt;<b>path</b>()</dt> 
<dd>The path represents the location where the node is, like a symbolic link, how you got there.</dd>
</dl> <h3>Scanning</h3>
<dl> 
<dt>$obj-&gt;<b>childs</b>()</dt> 
<dd>Returns the child nodes which fulfil the filter requirements. In LIST context as list, in SCALAR context as reference to an ARRAY.</dd> 
<dt>$obj-&gt;<b>currentChild</b>()</dt> 
<dd>Returns the current child node.</dd> 
<dt>$obj-&gt;<b>firstChild</b>()</dt> 
<dd>Returns the first child node. Does not change the current position.</dd> 
<dt>$obj-&gt;<b>lastChild</b>()</dt> 
<dd>Returns the last child node which fulfills the requirements. Does not change the current position.</dd> 
<dt>$obj-&gt;<b>nextChild</b>()</dt> 
<dd>Returns the next child when available, otherwise &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>nrChildren</b>()</dt> 
<dd>Returns the number of childnodes which fulfill the restriction.</dd> 
<dt>$obj-&gt;<b>previousChild</b>()</dt> 
<dd>Returns the previous child when available, otherwise &quot;undef&quot;.</dd>
</dl> <h3>simplify XML node access</h3>
<dl> 
<dt>$obj-&gt;<b>currentContent</b>()</dt> 
<dd>Returns the textContent of the <b>currentChild()</b> node, or undef.</dd> 
<dt>$obj-&gt;<b>currentLocal</b>()</dt> 
<dd>Returns the local name of the <b>currentChild()</b>, or the empty string.</dd> 
<dt>$obj-&gt;<b>currentType</b>()</dt> 
<dd>Returns the type of the <b>currentChild()</b>, or the empty string.</dd> 
<dt>$obj-&gt;<b>nodeLocal</b>()</dt> 
<dd>Returns the local name of the <b>node()</b>, or the empty string.</dd> 
<dt>$obj-&gt;<b>nodeNil</b>()</dt> 
<dd>Returns true if the current node has &quot;xsi:type=&quot;true&quot;&quot;.</dd> 
<dt>$obj-&gt;<b>nodeType</b>()</dt> 
<dd>Returns the type of the <b>node()</b>, or the empty string.</dd> 
<dt>$obj-&gt;<b>textContent</b>()</dt> 
<dd>Returns the textContent of the <b>node()</b>, or undef.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
