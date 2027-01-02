---
title: "HTML::Microformats::Utilities(3)"
name: "html-microformats-utilities"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-utilities/"
description: "HTML::Microformats::Utilities – utility functions for searching and manipulating HTML"
---

<p>HTML::Microformats::Utilities – utility functions for searching and manipulating HTML</p> <h2>DESCRIPTION</h2>
<p>This module includes a few functions for searching and manipulating HTML trees.</p>
<dl> 
<dt>&quot;searchClass($class, $node, [$prefix])&quot;</dt> 
<dd>Returns a list of elements which are descendents of $node and have class name $class. <p>$class can be a plain string, or a regular expression.</p> <p>If $prefix is supplied it is used as an optional prefix for $class. For example, with $class 'bar' and $prefix 'foo', searchClass will look for all of the following classes: 'bar', 'foobar', 'foo-bar' and 'foo:bar'.</p> </dd> 
<dt>&quot;searchAncestorClass($class, $node, [$skip])&quot;</dt> 
<dd>Returns the first element which is an ancestor of $node having class name $class. <p>$class can be a plain string, or a regular expression.</p> <p>$skip is the number of levels of ancestor to skip. If $skip is 0, then potentially searchAncestorClass will return $node itself. If $skip is 1, then it will not return $node but could potentially return its parent, and so on.</p> </dd> 
<dt>&quot;searchRel($relationship, $node)&quot;</dt> 
<dd>Returns a list of elements which are descendents of $node and have relationship $relationship. <p>$relationship can be a plain string, or a regular expression.</p> </dd> 
<dt>&quot;searchRev($relationship, $node)&quot;</dt> 
<dd>As per searchRel, but uses the rev attribute.</dd> 
<dt>&quot;searchID($id, $node)&quot;</dt> 
<dd>Returns a descendent of $node with id attribute $id, or undef.</dd> 
<dt>&quot;searchAncestorTag($tagname, $node)&quot;</dt> 
<dd>Returns the nearest ancestor of $node with tag name $tagname, or undef.</dd> 
<dt>&quot;stringify($node, \%options)&quot;</dt> 
<dd>Returns a stringified version of a DOM element. This is conceptually equivalent to &quot;$node-&gt;textContent&quot;, but follows microformat-specific stringification rules, including value excerption, the abbr pattern and so on.</dd> 
<dt>&quot;xml_stringify($node)&quot;</dt> 
<dd>Returns an XML serialisation of a DOM element. This is conceptually equivalent to &quot;$node-&gt;toStringEC14N&quot;, but hides certain attributes which HTML::Microformats::DocumentContext adds for internal processing.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
