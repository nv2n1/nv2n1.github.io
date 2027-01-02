---
title: "Pod::Abstract::Path(3)"
name: "pod-abstract-path"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-path/"
description: "Pod::Abstract::Path – Search for POD nodes matching a path within a document tree."
---

<p>Pod::Abstract::Path – Search for POD nodes matching a path within a document tree.</p> <h2>SYNOPSIS</h2>
<pre><code> /head1(1)/head2          # All head2 elements under
                          # the 2nd head1 element
 //item                   # All items anywhere
 //item[@label =~ {^\*$}] # All items with '*' labels.
 //head2[/hilight]        # All head2 elements containing
                          # "hilight" elements
 # Top level head1s containing head2s that have headings matching
 # "NAME", and also have at least one list somewhere in their
 # contents.
 /head1[/head2[@heading =~ {NAME}]][//over]
 # Top level headings having the same title as the following heading.
 /head1[@heading = &gt;&gt;@heading]
 # Top level headings containing at least one subheading with the same
 # name.
 /head1[@heading = ./head2@heading]</code></pre><h2>DESCRIPTION</h2>
<p>Pod::Abstract::Path is a path selection syntax that allows fast and easy traversal of Pod::Abstract documents. While it has a simple syntax, there is significant complexity in the queries that you can create.</p>
<p>Not all of the designed features have yet been implemented, but it is currently quite useful, and all of the filters in &quot;paf&quot; make use of Pod Paths.</p> <h3>SYMBOLS:</h3>
<dl> 
<dt>/</dt> 
<dd>Selects children of the left hand side.</dd> 
<dt>//</dt> 
<dd>Selects all descendants of the left hand side.</dd> 
<dt>(<i>index</i>)</dt> 
<dd>Selects only the element at <i>index</i>.</dd> 
<dt>.</dt> 
<dd>Selects the current node - this is a NOP that can be used in expressions.</dd> 
<dt>..</dt> 
<dd>Selects the parent node. If there are multiple nodes selected, all of their parents will be included.</dd> 
<dt>...</dt> 
<dd>Selects ALL parent nodes, up to the document root. e.g, &quot;...&quot; on a paragraph in a head3 will yield the head3, head2, head1 and root nodes (in that order). <p>Practical application: Find the first enclosing heading node:</p>  <pre> ...[@heaading](0)
    </pre> </dd> 
<dt>^</dt> 
<dd>Selects the root node of the tree for the current node. This allows you to escape from a nested expression. Note that this is the ROOT node, not the node that you started from. <p>If you want to evaluate an expression from a node as though it were the root node, the easiest ways are to detach or dup it - otherwise the root operator will find the original root node.</p> </dd> 
<dt>name, #cut, :text, :verbatim, :paragraph</dt> 
<dd>Any element name, or symbolic type name, will restrict the selection to only elements matching that type. e.g, &quot;&quot;//:paragraph&quot;&quot; will select all descendants, anywhere, but then restrict that set to only &quot;:paragraph&quot; type nodes. <p>Names together separated by spaces will match all of those names - e.g: &quot;//head1 over&quot; will match all lists and all head1s.</p> </dd> 
<dt>&amp;, | (union and intersection)</dt> 
<dd>Union will take expressions on either side, and return all nodes that are members of either set. Intersection returns nodes that are members of BOTH sets. These can be used to extend expressions, and within [ expressions ] where a path is supported (left side of a match, left or right side of an = sign). These are NOT logical and/or, though a similar effect can be induced through these operators.</dd> 
<dt>@attrname</dt> 
<dd>The named attribute of the nodes on the left hand side. Current attributes are @heading for head1 through head4, and @label for list items.</dd> 
<dt>[ expression ]</dt> 
<dd>Select only the left hand elements that match the expression in the brackets. The expression will be evaluated from the point of view of each node in the current result set. <p>Expressions can be:</p> </dd>
</dl> <dl> 
<dt>simple: &quot;[/head2]&quot;</dt> 
<dd>Any regular path will be true if there are any nodes matched. The above example will be true if there are any head2 nodes as direct children of the selected node.</dd> 
<dt>regex match: &quot;[@heading =~ {FOO}]&quot;</dt> 
<dd>A regex match will be true if the left hand expression has nodes that match the regular expression between the braces on the right hand side. The above example will match anything with a heading containing &quot;FOO&quot;. <p>Optionally, the right hand closing brace may have the &quot;i&quot; modifier to cause case-insensitive matching. i.e &quot;[@heading =~ {foo}i]&quot; will match &quot;foo&quot; or &quot;fOO&quot;.</p> </dd> 
<dt>complement: &quot;[! /head2 ]&quot;</dt> 
<dd>Reverses the remainder of the expression. The above example will match anything <b>without</b> a child head2 node.</dd> 
<dt>compare operators: eg. &quot;[ /node1 eq /node2 ]&quot;</dt> 
<dd>Matches nodes where the operator is satistied for at least one pair of nodes. The right hand expression can be a constant string (single quoted: 'string', or a second expression. If two expressions are used, they are matched combinationally - i.e, all result nodes on the left are matched against all result nodes on the right. Both sides may contain nested expressions. <p>The following Perl compatible operators are supported:</p> <p>String: &quot; eq gt lt le ge ne &quot;</p> <p>Numeric: &quot;== &lt; &gt; &lt;= &gt;= !=&quot;</p> </dd>
</dl>  <h2>PERFORMANCE</h2>
<p>Pod::Abstract::Path is not designed to be fast. It is designed to be expressive and useful, but it involves successive expand/de-duplicate/linear search operations and doing this with large documents containing many nodes is not suitable for high performance systems.</p>
<p>Simple expressions can be fast enough, but there is nothing to stop you from writing &quot;//[&lt;condition&gt;]&quot; and linear-searching all 10,000 nodes of your Pod document. Use with caution in interactive systems.</p> <h2>INTERFACE</h2>
<p>It is recommended you use the &quot;Pod::Abstract::Node-&gt;select&quot; method to evaluate Path expressions.</p>
<p>If you wish to generate paths for use in other modules, use &quot;parse_path&quot; to generate a parse tree, pass that as an argument to &quot;new&quot;, then use &quot;process&quot; to evaluate the expression against a list of nodes. You can re-use the same parse tree to process multiple lists of nodes in this fashion.</p> <h2>METHODS</h2> <h3>filter_unique</h3>
<p>It is possible during processing - especially using ^ or .. operators - to generate many duplicate matches of the same nodes. Each pass around the loop, we filter to unique nodes so that duplicates cannot inflate more than one time.</p>
<p>This effectively means that &quot;//^&quot; (however awful that is) will match one node only - just really inefficiently.</p> <h3>parse_path</h3>
<p>Parse a list of lexemes and generate a driver tree for the process method. This is a simple recursive descent parser with one element of lookahead.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
