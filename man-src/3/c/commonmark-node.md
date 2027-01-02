---
title: "CommonMark::Node(3)"
name: "commonmark-node"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commonmark-node/"
description: "CommonMark::Node – Node of the CommonMark parse tree"
---

<p>CommonMark::Node – Node of the CommonMark parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>    my $html = $node-&gt;render(format =&gt; 'html');
    my $header    = $doc-&gt;first_child;
    my $level     = $header-&gt;get_header_level;
    my $paragraph = $header-&gt;next;
    my $link = CommonMark::Node-&gt;new(CommonMark::NODE_LINK);
    $link-&gt;set_url('http://example.com/');
    my $text = CommonMark::Node-&gt;new(CommonMark::NODE_TEXT);
    $text-&gt;set_literal('link text');
    $link-&gt;append_child($link_text);
    $paragraph-&gt;append_child($link);
    $doc-&gt;render_html;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CommonMark::Node&quot; represents a node of the parse tree.</p> <h3>new</h3>
<pre>   my $node = CommonMark::Node-&gt;new($type);
</pre>
<p>Creates a new node of type $type. See &quot;Node types&quot; for a list of types. Note that the node creation functions provide a more powerful interface.</p> <h3>Rendering</h3>
<p><i>&quot;render&quot;</i><i></i></p>

<pre>    my $result = $node-&gt;render(
        format        =&gt; $string,
        sourcepos     =&gt; $bool,    # Optional
        hardbreaks    =&gt; $bool,    # Optional
        nobreaks      =&gt; $bool,    # Optional
        unsafe        =&gt; $bool,    # Optional
        width         =&gt; $int,     # Optional
    );
</pre>
<p>Convenience function to render documents. Supported &quot;format&quot;s are 'html', 'xml', 'man', 'commonmark', and 'latex'.</p>
<p>The &quot;width&quot; specifies the number of characters at which lines are broken, and is passed to renderers that support it. A value of 0 disables line wrapping. The default is 0.</p>
<p>The remaining options enable the respective render options:</p>
<ul> <li>&quot;sourcepos&quot;</li> <li>&quot;hardbreaks&quot;</li> <li>&quot;unsafe&quot;</li> <li>&quot;nobreaks&quot;</li> <li>&quot;safe&quot; (no-op as of libcmark 0.29)</li>
</ul>
<p><i>&quot;render_*&quot;</i><i></i></p>

<pre>    my $html  = $node-&gt;render_html( [$options] )
    my $xml   = $node-&gt;render_xml( [$options] )
    my $man   = $node-&gt;render_man( [$options], [$width] )
    my $md    = $node-&gt;render_commonmark( [$options], [$width] )
    my $latex = $node-&gt;render_latex( [$options], [$width] )
</pre>
<p>These methods render the contents of the node in the respective format.</p>
<p>$options is a bit field created by ORing render options. It may be omitted and defaults to &quot;OPT_DEFAULT&quot;.</p>
<p>$width specifies the number of characters at which lines are broken. A value of 0 disables line wrapping. The default is 0.</p> <h3>Render options</h3>
<p>Render options can be imported from CommonMark with tag &quot;opt&quot;.</p>

<pre>    use CommonMark qw(:opt);
</pre>
<dl> 
<dt>&quot;OPT_SOURCEPOS&quot;</dt> 
<dd>Adds information about line numbers in the source file to the XML and HTML formats.</dd> 
<dt>&quot;OPT_HARDBREAKS&quot;</dt> 
<dd>Translates &quot;softbreak&quot; nodes (typically corresponding to newlines in the input) to hard line breaks. This is only supported by some renderers. The HTML renderer, for example, generates a &quot;&lt;br /&gt;&quot; instead of a newline character.</dd> 
<dt>&quot;OPT_NOBREAKS&quot;</dt> 
<dd>Translates &quot;softbreak&quot; nodes to spaces. Requires libcmark 0.26 or higher.</dd> 
<dt>&quot;OPT_UNSAFE&quot;</dt> 
<dd>Only affects the HTML renderer. It allows raw HTML blocks and some dangerous links.</dd> 
<dt>&quot;OPT_OPT_SAFE&quot;</dt> 
<dd>Replaces raw HTML with a placeholder HTML comment. This option has no effect with libcmark 0.29 or higher, where &quot;Safe&quot; mode is the default.</dd>
</dl>
<p>See the documentation of <i>libcmark</i> for a more detailed explanation of the render options.</p> <h3>Accessors</h3>
<pre>    # Integer values
    my $int = $node-&gt;get_type;
    my $int = $node-&gt;get_header_level;
    my $int = $node-&gt;get_list_type;
    my $int = $node-&gt;get_list_delim;
    my $int = $node-&gt;get_list_start;
    my $int = $node-&gt;get_list_tight;
    my $int = $node-&gt;get_start_line;
    my $int = $node-&gt;get_start_column;
    my $int = $node-&gt;get_end_line;
    my $int = $node-&gt;get_end_column;
    $node-&gt;set_header_level($int);
    $node-&gt;set_list_type($int);
    $node-&gt;set_list_delim($int);
    $node-&gt;set_list_start($int);
    $node-&gt;set_list_tight($int);
    # String values
    my $string = $node-&gt;get_type_string;
    my $string = $node-&gt;get_literal;
    my $string = $node-&gt;get_title;
    my $string = $node-&gt;get_url;
    my $string = $node-&gt;get_fence_info;
    my $string = $node-&gt;get_on_enter;
    my $string = $node-&gt;get_on_exit;
    $node-&gt;set_literal($string);
    $node-&gt;set_title($string);
    $node-&gt;set_url($string);
    $node-&gt;set_fence_info($string);
    $node-&gt;set_on_enter($string);
    $node-&gt;set_on_exit($string);
</pre>
<p>Various accessors to get and set integer and string values of a node. Not all values are supported by every type of node. Getters return 0 or &quot;undef&quot; for unsupported values. Setters die on failure.</p>
<p>See &quot;Constants&quot; for a list of constants used for node types, list types, and list delimiters.</p> <h3>Tree traversal</h3>
<pre>    my $iterator = $node-&gt;iterator;
</pre>
<p>Creates a new CommonMark::Iterator to walk through the descendants of the node.</p>

<pre>    my $next   = $node-&gt;next;
    my $prev   = $node-&gt;previous;
    my $parent = $node-&gt;parent;
    my $child  = $node-&gt;first_child;
    my $child  = $node-&gt;last_child;
</pre>
<p>These methods return the respective node in the tree structure.</p> <h3>Tree manipulation</h3>
<pre>    $node-&gt;unlink;
    $node-&gt;replace($other);
    $node-&gt;insert_before($other);
    $node-&gt;insert_after($other);
    $node-&gt;prepend_child($other);
    $node-&gt;append_child($other);
</pre>
<p>&quot;unlink&quot; removes a node and all its descendants from the tree.</p>
<p>&quot;replace&quot; replaces $node with $other, unlinking $node.</p>
<p>&quot;insert_before&quot; and &quot;insert_after&quot; insert the $other node before or after $node. &quot;append_child&quot; and &quot;prepend_child&quot; append or prepend $other to the children of $node. $other is unlinked before it is moved to its new position.</p>
<p>These methods may die on failure, for example if the document structure is violated.</p> <h3>Constants</h3>
<p><i>Node types</i></p>

<pre>    CommonMark::NODE_NONE =&gt; 0
    CommonMark::NODE_DOCUMENT
    CommonMark::NODE_BLOCK_QUOTE
    CommonMark::NODE_LIST
    CommonMark::NODE_ITEM
    CommonMark::NODE_CODE_BLOCK
    CommonMark::NODE_HTML_BLOCK
    CommonMark::NODE_CUSTOM_BLOCK
    CommonMark::NODE_PARAGRAPH
    CommonMark::NODE_HEADING
    CommonMark::NODE_THEMATIC_BREAK
    CommonMark::NODE_TEXT
    CommonMark::NODE_SOFTBREAK
    CommonMark::NODE_LINEBREAK
    CommonMark::NODE_CODE
    CommonMark::NODE_HTML_INLINE
    CommonMark::NODE_CUSTOM_INLINE
    CommonMark::NODE_EMPH
    CommonMark::NODE_STRONG
    CommonMark::NODE_LINK
    CommonMark::NODE_IMAGE
</pre>
<p>Node types can be imported from CommonMark with tag &quot;node&quot;.</p>

<pre>    use CommonMark qw(:node);
</pre>
<p><i>List types</i></p>

<pre>    CommonMark::NO_LIST =&gt; 0
    CommonMark::BULLET_LIST
    CommonMark::ORDERED_LIST
</pre>
<p>List types can be imported from CommonMark with tag &quot;list&quot;.</p>

<pre>    use CommonMark qw(:list);
</pre>
<p><i>Delimiter types for ordered lists</i></p>

<pre>    CommonMark::NO_DELIM =&gt; 0
    CommonMark::PERIOD_DELIM
    CommonMark::PAREN_DELIM
</pre>
<p>Delimiter types can be imported from CommonMark with tag &quot;delim&quot;.</p>

<pre>    use CommonMark qw(:delim);
</pre> <h2>COPYRIGHT</h2>
<p>This software is copyright (C) by Nick Wellnhofer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
