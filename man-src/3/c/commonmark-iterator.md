---
title: "CommonMark::Iterator(3)"
name: "commonmark-iterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-commonmark-iterator/"
description: "CommonMark::Iterator – Iterate CommonMark nodes"
---

<p>CommonMark::Iterator – Iterate CommonMark nodes</p> <h2>SYNOPSIS</h2>
<pre><code>    use CommonMark qw(:node :event);
    my $iter = $doc-&gt;iterator;
    while (my ($ev_type, $node) = $iter-&gt;next) {
        my $node_type = $node-&gt;get_type;
        if ($node_type == NODE_PARAGRAPH) {
            if ($ev_type == EVENT_ENTER) {
                print("&lt;p&gt;");
            }
            else {
                print("&lt;/p&gt;\n");
            }
        }
        elsif ($node_type == NODE_TEXT) {
            print($node-&gt;get_literal);
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CommonMark::Iterator&quot; provides a convenient way to walk through the nodes in a parse tree.</p> <h3>Construction</h3>
<pre>   my $iterator = $node-&gt;iterator;
</pre>
<p>Creates an iterator from a node. $node is the root node of the iterator.</p> <h3>next</h3>
<pre>    my $ev_type = $iterator-&gt;next;
    my ($ev_type, $node) = $iterator-&gt;next;
</pre>
<p>The contents of the iterator are initially undefined. After the first and each subsequent call to &quot;next&quot;, the iterator holds a new event type and a new current node. In scalar context, &quot;next&quot; returns the new event type. In list context, it returns a 2-element list consisting of the new event type and the new current node.</p>
<p>Event types are:</p>

<pre>    CommonMark::EVENT_DONE
    CommonMark::EVENT_ENTER
    CommonMark::EVENT_EXIT
</pre>
<p>Event types can be imported from CommonMark with tag &quot;event&quot;.</p>

<pre>    use CommonMark qw(:event);
</pre>
<p>The iterator starts by visiting the root node. Every visited node &quot;V&quot; generates the following sequence of events.</p>
<ul> <li>Enter the node. The event type is &quot;CommonMark::EVENT_ENTER&quot; and the current node is set to the entered node &quot;V&quot;.</li> <li>Visit all children of the node &quot;V&quot; from first to last applying this sequence of events recursively.</li> <li>Except for leaf nodes, exit the node. The event type is &quot;CommonMark::EVENT_EXIT&quot; and the current node is set to the original node &quot;V&quot;.</li>
</ul>
<p>After the root node was exited, the event type is set to &quot;CommonMark::EVENT_DONE&quot; and the current node to &quot;undef&quot;. In scalar context, &quot;next&quot; returns &quot;CommonMark::EVENT_DONE&quot;. In list context, it returns the empty list.</p>
<p>For leaf nodes, no exit events are generated. Leaf nodes comprise the node types that never have children:</p>

<pre>    CommonMark::NODE_HTML
    CommonMark::NODE_HRULE
    CommonMark::NODE_CODE_BLOCK
    CommonMark::NODE_TEXT
    CommonMark::NODE_SOFTBREAK
    CommonMark::NODE_LINEBREAK
    CommonMark::NODE_CODE
    CommonMark::NODE_INLINE_HTML
</pre>
<p>For other node types, an exit event is generated even if the node has no children.</p>
<p>It is safe to modify nodes after an exit event, or an enter event for leaf nodes. Otherwise, changes to the tree structure can result in undefined behavior.</p> <h3>Accessors</h3>
<pre>    my $node    = $iter-&gt;get_node;
    my $ev_type = $iter-&gt;get_event_type;
    my $node    = $iter-&gt;get_root;
</pre>
<p>These accessors return the current node, the current event type, and the root node.</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (C) by Nick Wellnhofer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
