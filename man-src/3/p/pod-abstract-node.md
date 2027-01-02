---
title: "Pod::Abstract::Node(3)"
name: "pod-abstract-node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-node/"
description: "Pod::Abstract::Node – Pod Document Node."
---

<p>Pod::Abstract::Node – Pod Document Node.</p> <h2>SYNOPSIS</h2>
<pre><code> $node-&gt;nest( @list );          # Nests list as children of $node. If they
                                # exist in a tree they will be detached.
 $node-&gt;clear;                  # Remove (detach) all children of $node
 $node-&gt;hoist;                  # Append all children of $node after $node.
 $node-&gt;detach;                 # Detaches intact subtree from parent
 $node-&gt;select( $path_exp );    # Selects the path expression under $node
 $node-&gt;select_into( $target, $path_exp );
                                # Selects into the children of the
                                # target node.  (copies)
 $node-&gt;insert_before($target); # Inserts $node in $target's tree
                                # before $target
 $node-&gt;insert_after($target);
 $node-&gt;push($target);          # Appends $target at the end of this node
 $node-&gt;unshift($target);       # Prepends $target at the start of this node
 $node-&gt;path();                 # List of nodes leading to this one
 $node-&gt;children();             # All direct child nodes of this one
 $node-&gt;next();                 # Following sibling if present
 $node-&gt;previous();             # Preceding sibling if present
 $node-&gt;duplicate();            # Duplicate node and children in a new tree.
 $node-&gt;pod;                    # Convert node back into literal POD
 $node-&gt;ptree;                  # Show visual (abbreviated) parse tree</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre> my $node = Pod::Abstract::Node-&gt;new(
    type =&gt; ':text', body =&gt; 'Some text',
 );
</pre>
<p>Creates a new, unattached Node object. This is NOT the recommended way to make nodes to add to a document, use Pod::Abstract::BuildNode for that. There are specific rules about how data must be set up for these nodes, and &quot;new&quot; lets you ignore them.</p>
<p>Apart from type and body, all other hash arguments will be converted into &quot;params&quot;, which may be internal data or node attributes.</p>
<p>Type may be:</p>
<ul> <li>A plain word, which is taken to be a command name.</li> <li>&quot;:paragraph&quot;, &quot;:text&quot;, &quot;:verbatim&quot; or &lt;:X&gt; (where X is an inline format letter). These will be treated as you would expect.</li> <li>&quot;#cut&quot;, meaning this is literal, non-pod text.</li>
</ul>
<p>Note that these do not guarantee the resulting document structure will match your types - types are derived from the document, not the other way around. If your types do not match your document they will mutate when it is reloaded.</p>
<p>See Pod::Abstract::BuildNode if you want to make nodes easily for creating/modifying a document tree.</p> <h3>ptree</h3>
<pre> print $n-&gt;ptree;
</pre>
<p>Produces a formatted, readable, parse tree. Shows node types, nesting structure, abbreviated text. Does NOT show all information, but shows enough to help debug parsing/traversal problems.</p> <h3>text</h3>
<pre> print $n-&gt;text;
</pre>
<p>Returns the text subnodes only of the given node, concatenated together - i,e, the text only with no formatting at all.</p> <h3>pod</h3>
<pre> print $n-&gt;pod;
</pre>
<p>Returns the node (and all subnodes) formatted as POD. A newly loaded node should produce the original POD text when pod is requested.</p> <h3>select</h3>
<pre> my @nodes = $n-&gt;select('/:paragraph[//:text =~ {TODO}]');
</pre>
<p>Select a pPath expression against this node. The above example will select all paragraphs in the document containing 'TODO' in any of their text nodes.</p>
<p>The returned values are the real nodes from the document tree, and manipulating them will transform the document.</p> <h3>select_into</h3>
<pre> $node-&gt;select_into($target_node, $path)
</pre>
<p>As with select, this will match a pPath expression against $node - but the resulting nodes will be copied and added as children to $target_node. The nodes that were added will be returned as a list.</p> <h3>type</h3>
<pre> $node-&gt;type( [ $new_type ] );
</pre>
<p>Get or set the type of the node.</p> <h3>body</h3>
<pre> $node-&gt;body( [ $new_body ] );
</pre>
<p>Get or set the node body text. This is NOT the child tree of the node, it is the literal text as used by text/verbatim nodes.</p>
<p>For a &quot;begin&quot; or &quot;for&quot; block, it is the text following the begin or for label. The children of the node are the contained text/nodes.</p> <h3>param</h3>
<pre> $node-&gt;param( $p_name [, $p_value ] );
</pre>
<p>Get or set the named parameter. Any value can be used, but for document attributes a Pod::Abstract::Node should be set.</p> <h3>link_info</h3>
<pre> my $link_info = $node-&gt;link_info;
</pre>
<p>For &quot;:L&quot; nodes (Links), break up the link according to the Perl Pod rules and return a hashref containing &quot;text&quot;, &quot;document&quot; and &quot;section&quot;.</p> <h3>duplicate</h3>
<pre> my $new_node = $node-&gt;duplicate;
</pre>
<p>Make a deep-copy of the node. The duplicate node returned has an identical document tree, but different node identifiers.</p> <h3>insert_before</h3>
<pre> $node-&gt;insert_before($target);
</pre>
<p>Inserts $node before $target, as a sibling of $target. If $node is already in a document tree, it will be removed from it's existing position.</p> <h3>insert_after</h3>
<pre> $node-&gt;insert_after($target);
</pre>
<p>Inserts $node after $target, as a sibling of $target. If $node is already in a document tree, it will be removed from it's existing position.</p> <h3>hoist</h3>
<pre> $node-&gt;hoist;
</pre>
<p>Inserts all children of $node, in order, immediately after $node. After this operation, $node will have no children. In pictures:</p>

<pre> - a
  - b
  - c
   - d
 -f
 $a-&gt;hoist; # -&gt;
 - a
 - b
 - c
  - d
 - f
</pre> <h3>clear</h3>
<pre> $node-&gt;clear;
</pre>
<p>Detach all children of $node. The detached nodes will be returned, and can be safely reused, but they will no longer be in the document tree.</p> <h3>push</h3>
<pre> $node-&gt;push($target);
</pre>
<p>Pushes $target at the end of $node's children.</p> <h3>nest</h3>
<pre> $node-&gt;nest(@new_children);
</pre>
<p>Adds @new_children to $node's children. The new nodes will be added at the end of any existing children. This can be considered the inverse of hoist.</p> <h3>unshift</h3>
<pre> $node-&gt;unshift($target);
</pre>
<p>The reverse of push, add a node to the start of $node's children.</p> <h3>serial</h3>
<pre> $node-&gt;serial;
</pre>
<p>The unique serial number of $node. This should never be modified.</p> <h3>attached</h3>
<pre> $node-&gt;attached;
</pre>
<p>Returns true if $node is attached to a document tree.</p> <h3>detach</h3>
<pre> $node-&gt;detach;
</pre>
<p>Removes a node from it's document tree. Returns true if the node was removed from a tree, false otherwise. After this operation, the node will be detached.</p>
<p>Detached nodes can be reused safely.</p> <h3>parent</h3>
<pre> my $parent = $node-&gt;parent;
</pre>
<p>Returns the parent of $node if available. Returns undef if no parent.</p> <h3>parents</h3>
<pre> my @parents = $node-&gt;parents;
</pre>
<p>Returns a list of the parents of $node, including $node.</p> <h3>path_to</h3>
<pre> my $path_to = $node-&gt;path_to;
</pre>
<p>Returns a ppath expression that will lead to the heading/item containing $node, as best as is possible by named nodes.</p> <h3>root</h3>
<pre> $node-&gt;root
</pre>
<p>Find the root node for the tree holding this node - this may be the original node if it has no parent.</p> <h3>children</h3>
<pre> my @children = $node-&gt;children;
</pre>
<p>Returns the children of the node in document order.</p> <h3>next</h3>
<pre> my $next = $node-&gt;next;
</pre>
<p>Returns the following sibling of $node, if one exists. If there is no following node undef will be returned.</p> <h3>previous</h3>
<pre> my $previous = $node-&gt;previous;
</pre>
<p>Returns the preceding sibling of $node, if one exists. If there is no preceding node, undef will be returned.</p> <h3>coalesce_body</h3>
<pre> $node-&gt;coalesce_body(':verbatim');
</pre>
<p>This performs node coalescing as required by perlpodspec. Successive verbatim nodes can be merged into a single node. This is also done with text nodes, primarily for =begin/=end blocks.</p>
<p>The named node type will be merged together in the child document wherever there are two or more successive nodes of that type. Don't use for anything except &quot;:text&quot; and &quot;:verbatim&quot; nodes unless you're really sure you know what you want.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 735:</dt> 
<dd>=cut found outside a pod block. Skipping to next block.</dd>
</dl>
