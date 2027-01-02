---
title: "Pod::Tree::Node(3)"
name: "pod-tree-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-node/"
description: "Pod::Tree::Node – nodes in a Pod::Tree"
---

<p>Pod::Tree::Node – nodes in a Pod::Tree</p> <h2>SYNOPSIS</h2>
<pre><code>  $node = Pod::Tree::Node-&gt;root     ( \@paragraphs );
  $node = Pod::Tree::Node-&gt;code     ( $paragraph   );
  $node = Pod::Tree::Node-&gt;verbatim ( $paragraph   );
  $node = Pod::Tree::Node-&gt;command  ( $paragraph   );
  $node = Pod::Tree::Node-&gt;ordinary ( $paragraph   );
  $node = Pod::Tree::Node-&gt;letter   ( $token       );
  $node = Pod::Tree::Node-&gt;sequence ( $letter, \@children );
  $node = Pod::Tree::Node-&gt;text     ( $text        );
  $node = Pod::Tree::Node-&gt;target   ( $target      );
  $node = Pod::Tree::Node-&gt;link     ( $node, $page, $section );
  
  $node-&gt;is_code     and ...
  $node-&gt;is_command  and ...
  $node-&gt;is_for      and ...
  $node-&gt;is_item     and ...
  $node-&gt;is_letter   and ...
  $node-&gt;is_list     and ...
  $node-&gt;is_ordinary and ...
  $node-&gt;is_pod      and ...
  $node-&gt;is_root     and ...
  $node-&gt;is_sequence and ...
  $node-&gt;is_text     and ...
  $node-&gt;is_verbatim and ...
  $node-&gt;is_link     and ...
  
  $node-&gt;is_c_head1  and ...
  $node-&gt;is_c_head2  and ...
  $node-&gt;is_c_head3  and ...
  $node-&gt;is_c_head4  and ...
  $node-&gt;is_c_cut    and ...
  $node-&gt;is_c_pod    and ...
  $node-&gt;is_c_over   and ...
  $node-&gt;is_c_back   and ...
  $node-&gt;is_c_item   and ...
  $node-&gt;is_c_for    and ...
  $node-&gt;is_c_begin  and ...
  $node-&gt;is_c_end    and ...
  
  $arg       = $node-&gt;get_arg       ;
  $brackets  = $node-&gt;get_brackets  ;
  $children  = $node-&gt;get_children  ;
  $command   = $node-&gt;get_command   ;
  $domain    = $node-&gt;get_domain    ;
  $item_type = $node-&gt;get_item_type ;
  $letter    = $node-&gt;get_letter    ;
  $list_type = $node-&gt;get_list_type ;
  $page      = $node-&gt;get_page      ;
  $raw       = $node-&gt;get_raw       ;
  $raw_kids  = $node-&gt;get_raw_kids  ;
  $section   = $node-&gt;get_section   ;
  $siblings  = $node-&gt;get_siblings  ;
  $target    = $node-&gt;get_target    ;
  $text      = $node-&gt;get_text      ;
  $type      = $node-&gt;get_type      ;
  $deep_text = $node-&gt;get_deep_text ;
  
  $node-&gt;force_text($text);
  $node-&gt;force_for;
  $node-&gt;parse_begin (\@nodes);
  $node-&gt;set_children(\@children);
  $node-&gt;make_sequences;
  $node-&gt;parse_links;
  $node-&gt;unescape;
  $node-&gt;consolidate;
  $node-&gt;make_lists;
  $node-&gt;clone;
  $node-&gt;dump;
  
  Pod::Tree::Node-&gt;set_filename($filename);
  $filename = $node-&gt;get_filename;</code></pre><h2>REQUIRES</h2>
<p>Pod::Escapes</p> <h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::Node&quot; objects are nodes in a tree that represents a POD. Applications walk the tree to recover the structure and content of the POD.</p>
<p>Methods are provided for</p>
<ul> <li>creating nodes in the tree</li> <li>parsing the POD into nodes</li> <li>returning information about nodes</li> <li>walking the tree</li>
</ul> <h2>TREE STRUCTURE</h2> <h3>Root node</h3>
<p>The tree descends from a single root node; &quot;is_root&quot; returns true on this node and no other.</p>

<pre>        $children = $root-&gt;get_children
</pre>
<p>returns a reference to an array of nodes. These nodes represent the POD.</p> <h3>Node types</h3>
<p>For each node, call &quot;get_type&quot; to discover the type of the node</p>

<pre>        for $child (@$children)
        {
            $type = $child-&gt;get_type;
        }
</pre>
<p><i></i><i>$type</i><i></i> will be one of these strings:</p>
<dl> 
<dt>'root'</dt> 
<dd>The node is the root of the tree.</dd> 
<dt>'code'</dt> 
<dd>The node represents a paragraph that is not part of the POD.</dd> 
<dt>'verbatim'</dt> 
<dd>The node represents a verbatim paragraph.</dd> 
<dt>'ordinary'</dt> 
<dd>The node represents an ordinary paragraph.</dd> 
<dt>'command'</dt> 
<dd>The node represents an =command paragraph (but not an =over paragraph).</dd> 
<dt>'sequence'</dt> 
<dd>The node represents an interior sequence.</dd> 
<dt>'target'</dt> 
<dd>The node represents the target of a link (An L&lt;&gt; markup).</dd> 
<dt>'text'</dt> 
<dd>The node represents text that contains no interior sequences.</dd> 
<dt>'list'</dt> 
<dd>The node represents an =over list.</dd> 
<dt>'item'</dt> 
<dd>The node represents an item in an =over list.</dd> 
<dt>'for'</dt> 
<dd>The node represents a =for paragraph, or it represents the paragraphs between =begin/=end commands.</dd>
</dl>
<p>Here are instructions for walking these node types.</p> <h3>root node</h3>
<p>Call</p>

<pre>        $children = $node-&gt;get_children
</pre>
<p>to get a list of nodes representing the POD.</p> <h3>code nodes</h3>
<p>A code node contains the text of a paragraph that is not part of the POD, for example, a paragraph that follows an &quot;=cut&quot; command. Call</p>

<pre>        $text = $node-&gt;get_text
</pre>
<p>to recover the text of the paragraph.</p> <h3>verbatim nodes</h3>
<p>A verbatim node contains the text of a verbatim paragraph. Call</p>

<pre>        $text = $node-&gt;get_text
</pre>
<p>to recover the text of the paragraph.</p> <h3>ordinary nodes</h3>
<p>An ordinary node represents the text of an ordinary paragraph. The text is parsed into a list of text and sequence nodes; these nodes are the children of the ordinary node. Call</p>

<pre>        $children = $node-&gt;get_children
</pre>
<p>to get a list of the children. Iterate over this list to recover the text of the paragraph.</p> <h3>command nodes</h3>
<p>A command node represents an =command paragraph. Call</p>

<pre>        $command = $node-&gt;get_command;
</pre>
<p>to recover the name of the command. The name is returned <i>without</i> the equals sign.</p>
<p>=over paragraphs are represented by list nodes, not command nodes; see &quot;list nodes&quot;, below.</p>
<p>The text of a command paragraph is parsed into a list of text and sequence nodes; these nodes are the children of the command node. Call</p>

<pre>        $children = $node-&gt;get_children;
</pre>
<p>to get a list of the children. Iterate over this list to recover the text of the paragraph.</p> <h3>sequence nodes</h3>
<p>A sequence node represents a single interior sequence (a &lt;&gt; markup). Call</p>

<pre>        $node-&gt;get_letter
</pre>
<p>to recover the original markup letter. The contents of the markup are parsed into a list of text and sequence nodes; these nodes are the children of the sequence node. Call</p>

<pre>        $node-&gt;get_children
</pre>
<p>to recover them.</p>
<p>Z&lt;&gt; and E&lt;&gt; markups do not generate sequence nodes; these markups are expanded by &quot;Pod::Tree&quot; when the tree is built.</p> <h3>target nodes</h3>
<p>If a sequence node represents a link (an &quot;L&lt;&gt;&quot; markup), then</p>

<pre>        is_link $node
</pre>
<p>returns true and</p>

<pre>        $target = $node-&gt;get_target
</pre>
<p>returns a node representing the target of the link.</p>
<p>&quot;Pod::Tree::Node&quot; can represent targets in two <i>domains</i>: &quot;POD&quot; and &quot;HTTP&quot;. The &quot;POD&quot; domain represents the</p>

<pre>        L&lt;page/section&gt;
</pre>
<p>markups that are described in perlpod. The &quot;HTTP&quot; domain represents &quot;L&lt;&gt;&quot; markups that contain a URL, e.g.</p>

<pre>        L&lt;http://foo.bar.com/page.html#fragment&gt;
</pre>
<p>Call</p>

<pre>        $domain = $target-&gt;get_domain
</pre>
<p>to discover the domain of the target. For targets in the POD domain, call</p>

<pre>        $page    = $target-&gt;get_page;
        $section = $target-&gt;get_section;
</pre>
<p>to recover the man page and section that the link refers to. For targets in the HTTP domain, call</p>

<pre>        $url     = $target-&gt;get_page;
</pre>
<p>to recover the URL for the link.</p>
<p><i></i><i>$target</i><i></i> is used only for constructing hyper-links; the text to be displayed for the link is recovered by walking the children of <i></i><i>$node</i><i></i>, as for any other interior sequence.</p> <h3>text nodes</h3>
<p>A text node represents text that contains no interior sequences. Call</p>

<pre>        $text = $node-&gt;get_text
</pre>
<p>to recover the text.</p> <h3>list nodes</h3>
<p>A list node represents an =over list. Call</p>

<pre>        $list_type = $node-&gt;get_list_type;
</pre>
<p>to discover the type of the list. This will be one of the strings</p>
<dl> 
<dt>'bullet'</dt> 
 
<dt>'number'</dt> 
 
<dt>'text'</dt> 

</dl>
<p>The type of a list is the type of the first item in the list.</p>
<p>The children of a list node are item nodes; each item node represents one item in the list.</p>
<p>You can call</p>

<pre>        $node-&gt;get_arg;
</pre>
<p>to recover the indent value following the =over.</p> <h3>item nodes</h3>
<p>An item node represents one item in an =over list. Call</p>

<pre>        $item_type = $node-&gt;get_item_type;
</pre>
<p>to discover the type of the item. This will be one of the strings shown above for &quot;list nodes&quot;. Typically, all the items in a list have the same type, but &quot;Pod::Tree::Node&quot; doesn't assume this.</p>
<p>The children of an item node represent the text of the =item paragraph; this is usually of interest only for 'text' items. Call</p>

<pre>        $children = $node-&gt;get_children
</pre>
<p>to get a list of the children; these will be sequence and text nodes, as for any other =command paragraph.</p>
<p>Each item node also has a list of nodes representing all the paragraphs following it, up to the next =item command, or the end of the list. These nodes are called <i>siblings</i> of the item node. Call</p>

<pre>        $siblings = $node-&gt;get_siblings
</pre>
<p>to get a list of sibling nodes.</p> <h3>for nodes</h3>
<p>for nodes represent text that is to be passed to an external formatter. Call</p>

<pre>        $formatter = $node-&gt;get_arg;
</pre>
<p>to discover the name of the formatter. Call</p>

<pre>        $text = $node-&gt;get_text;
</pre>
<p>to obtain the text to be passed to the formatter. This will either be the text of an =for command, or all of the text between =begin and =end commands.</p> <h3>Walking the tree</h3>
<p>PODs have a recursive structure; therefore, any application that walks a Pod::Tree must also be recursive. See <i>skeleton</i> for an example of the necessary code.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<p>These methods construct &quot;Pod::Tree::Node&quot; objects. They are used to build trees. They aren't necessary to walk trees.</p>

<pre>  $node = root     Pod::Tree::Node \@paragraphs;
  $node = code     Pod::Tree::Node $paragraph;
  $node = verbatim Pod::Tree::Node $paragraph;
  $node = command  Pod::Tree::Node $paragraph;
  $node = ordinary Pod::Tree::Node $paragraph;
  $node = letter   Pod::Tree::Node $token;
  $node = sequence Pod::Tree::Node $letter, \@children;
  $node = text     Pod::Tree::Node $text;
  $node = target   Pod::Tree::Node $target;
  $node = link     Pod::Tree::Node $node, $page, $section;
</pre>
<dl> 
<dt><i></i><i>$link</i><i></i> = &quot;Pod::Tree::Node&quot;-&gt;&quot;link&quot;(<i></i><i>$node</i><i></i>, <i></i><i>$page</i><i></i>, <i></i><i>$section</i><i></i>)</dt> 
<dd>Creates a new sequence node representing an &quot;L&lt;&gt;&quot; markup. <i></i><i>$node</i><i></i> becomes the sole child of the new node. The target of the node is constructed from <i></i><i>$page</i><i></i> and <i></i><i>$section</i><i></i>. <p>This method isn't used to parse PODs. It is provided for applications that want to create new links in an existing &quot;Pod::Tree&quot; structure.</p> </dd>
</dl> <h3>Tests</h3>
<p>These methods return true iff <i></i><i>$node</i><i></i> has the type indicated by the method name.</p>

<pre>  is_code     $node and ...
  is_command  $node and ...
  is_for      $node and ...
  is_item     $node and ...
  is_letter   $node and ...
  is_link     $node and ...
  is_list     $node and ...
  is_ordinary $node and ...
  is_pod      $node and ...
  is_root     $node and ...
  is_sequence $node and ...
  is_text     $node and ...
  is_verbatim $node and ...
</pre>
<p>&quot;is_pod&quot; returns true for all nodes except code, &quot;=pod&quot;, and &quot;=cut&quot; nodes.</p>
<p>These methods return true iff <i></i><i>$node</i><i></i> is a command node, and the command is the one indicated by the method name.</p>

<pre>  is_c_head1  $node and ...
  is_c_head2  $node and ...
  is_c_head3  $node and ...
  is_c_head4  $node and ...
  is_c_cut    $node and ...
  is_c_pod    $node and ...
  is_c_over   $node and ...
  is_c_back   $node and ...
  is_c_item   $node and ...
  is_c_for    $node and ...
  is_c_begin  $node and ...
  is_c_end    $node and ...
</pre> <h3>Accessors</h3>
<p>These methods return information about nodes. Most accessors are only relevant for certain types of nodes.</p>
<dl> 
<dt><i></i><i>$arg</i><i></i> = &quot;get_arg&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the argument of <i></i><i>$node</i><i></i>. This is the number following an =over command, or the name of an external translator for =for, =begin, and =end commands. Only relevant for these four command nodes.</dd> 
<dt><i></i><i>$brackets</i><i></i> = &quot;get_brackets&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Only relevant for for nodes. <p>If the node represents an =for command, <i>@$brackets</i> is a single-element list. The list element is the text of the =for command and its argument, i.e. the name of the external formatter.</p> <p>If the node represents a =begin/=end construct, <i>@$brackets</i> is a two-element list containing the text of the =begin and =end paragraphs.</p> </dd> 
<dt><i></i><i>$children</i><i></i> = &quot;get_children&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns a reference to the list of nodes that are children of <i></i><i>$node</i><i></i>. May be called on any node. The list may be empty.</dd> 
<dt><i></i><i>$command</i><i></i> = &quot;get_command&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the name of a command, without the equals sign. Only relevant for command nodes.</dd> 
<dt><i></i><i>$domain</i><i></i> = &quot;get_domain&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Only relevant for target nodes. Returns the domain of the target. This will be one of the strings</dd>
</dl> <dl> 
<dt>'HTTP'</dt> 
 
<dt>'POD'</dt> 

</dl> 
<dl> 
<dt><i></i><i>$item_type</i><i></i> = &quot;get_item_type&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the type of an item node. The type will be one of</dd>
</dl> <dl> 
<dt>'bullet'</dt> 
 
<dt>'number'</dt> 
 
<dt>'text'</dt> 

</dl> 
<dl> 
<dt><i></i><i>$letter</i><i></i> = &quot;get_letter&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the letter that introduces an interior sequence. Only relevant for sequence nodes.</dd> 
<dt><i></i><i>$list_type</i><i></i> = &quot;get_list_type&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the type of a list node. The type of a list node is the type of the first item node in the list.</dd> 
<dt><i></i><i>$page</i><i></i> = &quot;get_page&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Only relevant for target nodes. For targets in the &quot;POD&quot; domain, returns the man page that is the target of the link. For targets in the &quot;HTTP&quot; domain, returns the URL that is the target of the link.</dd> 
<dt><i></i><i>$raw</i><i></i> = &quot;get_raw&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the original text of a paragraph. Currently provided for command, verbatim, and ordinary paragraphs.</dd> 
<dt><i></i><i>$raw_kids</i><i></i> = &quot;get_raw_kids&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Only provided for L&lt;&gt; sequence nodes. Returns a reference to a list of nodes representing the entire text of the L&lt;&gt; sequence, including any part following a vertical bar (|). <p>The original text of the L&lt;&gt; markup can be reconstructed from this list.</p> </dd> 
<dt><i></i><i>$section</i><i></i> = &quot;get_section&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Only relevant for target nodes in the &quot;POD&quot; domain. Returns the section that is the target of a link.</dd> 
<dt><i></i><i>$siblings</i><i></i> = &quot;get_siblings&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the siblings of a node. May be called on any node. Only item nodes have siblings.</dd> 
<dt><i></i><i>$target</i><i></i> = &quot;get_target&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the target of a node. Only relevant for sequence nodes that represent links (&quot;L&lt;&gt;&quot; markups). &quot;is_link&quot; returns true on these nodes.</dd> 
<dt><i></i><i>$text</i><i></i> = &quot;get_text&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the text of a node. <i></i><i>$text</i><i></i> will not contain any interior sequences. Only relevant for text nodes.</dd> 
<dt><i></i><i>$type</i><i></i> = &quot;get_type&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Returns the type of <i></i><i>$node</i><i></i>. May be called on any node. See &quot;TREE STRUCTURE&quot; for descriptions of the node types.</dd> 
<dt><i></i><i>$deep_text</i><i></i> = &quot;get_deep_text&quot; <i></i><i>$node</i><i></i></dt> 
<dd>Recursively walks the children of a node, catenates together the text from each node, and returns all that text as a single string. All interior sequence markups are discarded. <p>&quot;get_deep_text&quot; is provided as a convenience for applications that want to ignore markups in a POD paragraph.</p> </dd>
</dl> <h3>Parsing</h3>
<p>These methods manipulate the tree while it is being built. They aren't necessary to walk the tree.</p>

<pre>  $node-&gt;force_text($text)
  $node-&gt;force_for;
  $node-&gt;parse_begin (\@nodes);
  $node-&gt;set_children(\@children);
  $node-&gt;make_sequences;
  $node-&gt;parse_links;
  $node-&gt;unescape;
  $node-&gt;consolidate;
  $node-&gt;make_lists;
</pre> <h3>Utility</h3>
<dl> 
<dt><i></i><i>$node</i><i></i>-&gt;&quot;clone&quot;</dt> 
<dd>Returns a deep copy of a node. Only implemented for &quot;text&quot; and &quot;sequence&quot; nodes.</dd> 
<dt><i></i><i>$node</i><i></i>-&gt;&quot;dump&quot;</dt> 
<dd>Returns a string containing a pretty-printed representation of the node. Calling &quot;dump&quot; on the root node of a tree will show the entire POD.</dd> 
<dt>&quot;Pod::Tree::Node&quot;-&gt;&quot;set_filename&quot;(<i></i><i>$filename</i><i></i>)</dt> 
<dd>Sets the file name to be reported in error messages.</dd> 
<dt><i></i><i>$filename</i><i></i> = $<i>node</i>-&gt;&quot;getfile_name&quot;</dt> 
<dd>Returns the file name set by &quot;set_file_name&quot;.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The <i>t/</i> directory in the &quot;Pod::Tree&quot; distribution contains examples of PODs, together with dumps of the trees that &quot;Pod::Tree&quot; constructs for them. The tree for &quot;t/&quot;<i>file</i>&quot;.pod&quot; is in &quot;t/&quot;<i>file</i>&quot;.p_exp&quot;.</p>
<p>&quot;Pod::Tree::Node::dump&quot; is a simple example of code that walks a POD tree.</p>
<p><i>skeleton</i> is a skeleton application that walks a POD tree.</p> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>There is no provision in perlpod for &quot;L&lt;&gt;&quot; markups to contain URLs, but due to popular demand, this is now supported in &quot;Pod::Tree::Node&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), &quot;Pod::Tree&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2004 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
