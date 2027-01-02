---
title: "Graph::Easy::Group(3)"
name: "graph-easy-group"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-group/"
description: "Graph::Easy::Group – A group of nodes (aka subgraph) in Graph::Easy"
---

<p>Graph::Easy::Group – A group of nodes (aka subgraph) in Graph::Easy</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $bonn = Graph::Easy::Node-&gt;new('Bonn');
        $bonn-&gt;set_attribute('border', 'solid 1px black');
        my $berlin = Graph::Easy::Node-&gt;new( name =&gt; 'Berlin' );
        my $cities = Graph::Easy::Group-&gt;new(
                name =&gt; 'Cities',
        );
        $cities-&gt;set_attribute('border', 'dashed 1px blue');
        $cities-&gt;add_nodes ($bonn);
        # $bonn will be ONCE in the group
        $cities-&gt;add_nodes ($bonn, $berlin);</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;Graph::Easy::Group&quot; represents a group of nodes in an &quot;Graph::Easy&quot; object. These nodes are grouped together on output.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>        my $group = Graph::Easy::Group-&gt;new( $options );
</pre>
<p>Create a new, empty group. $options are the possible options, see Graph::Easy::Node for a list.</p> <h3><b>error()</b></h3>
<pre>        $last_error = $group-&gt;error();
        $group-&gt;error($error);                  # set new messages
        $group-&gt;error('');                      # clear error
</pre>
<p>Returns the last error message, or '' for no error.</p> <h3><b>as_ascii()</b></h3>
<pre>        my $ascii = $group-&gt;as_ascii();
</pre>
<p>Return the group as a little box drawn in ASCII art as a string.</p> <h3><b>name()</b></h3>
<pre>        my $name = $group-&gt;name();
</pre>
<p>Return the name of the group.</p> <h3><b>id()</b></h3>
<pre>        my $id = $group-&gt;id();
</pre>
<p>Returns the group's unique ID number.</p> <h3><b>set_attribute()</b></h3>
<pre>        $group-&gt;set_attribute('border-style', 'none');
</pre>
<p>Sets the specified attribute of this (and only this!) group to the specified value.</p> <h3><b>add_member()</b></h3>
<pre>        $group-&gt;add_member($node);
        $group-&gt;add_member($group);
</pre>
<p>Add the specified object to this group and returns this member. If the passed argument is a scalar, will treat it as a node name.</p>
<p>Note that each object can only be a member of one group at a time.</p> <h3><b>add_node()</b></h3>
<pre>        $group-&gt;add_node($node);
</pre>
<p>Add the specified node to this group and returns this node.</p>
<p>Note that each object can only be a member of one group at a time.</p> <h3><b>add_edge()</b>, <b>add_edge_once()</b></h3>
<pre>        $group-&gt;add_edge($edge);                # Graph::Easy::Edge
        $group-&gt;add_edge($from, $to);           # Graph::Easy::Node or
                                                # Graph::Easy::Group
        $group-&gt;add_edge('From', 'To');         # Scalars
</pre>
<p>If passed an Graph::Easy::Edge object, moves the nodes involved in this edge to the group.</p>
<p>if passed two nodes, adds these nodes to the graph (unless they already exist) and adds an edge between these two nodes. See <b>add_edge_once()</b> to avoid creating multiple edges.</p>
<p>This method works only on groups that are part of a graph.</p>
<p>Note that each object can only be a member of one group at a time, and edges are automatically a member of a group if and only if both the target and the destination node are a member of the same group.</p> <h3><b>add_group()</b></h3>
<pre>        my $inner = $group-&gt;add_group('Group name');
        my $nested = $group-&gt;add_group($group);
</pre>
<p>Add a group as subgroup to this group and returns this group.</p> <h3><b>del_member()</b></h3>
<pre>        $group-&gt;del_member($node);
        $group-&gt;del_member($group);
</pre>
<p>Delete the specified object from this group.</p> <h3><b>del_node()</b></h3>
<pre>        $group-&gt;del_node($node);
</pre>
<p>Delete the specified node from this group.</p> <h3><b>del_edge()</b></h3>
<pre>        $group-&gt;del_edge($edge);
</pre>
<p>Delete the specified edge from this group.</p> <h3><b>add_nodes()</b></h3>
<pre>        $group-&gt;add_nodes($node, $node2, ... );
</pre>
<p>Add all the specified nodes to this group and returns them as a list.</p> <h3><b>nodes()</b></h3>
<pre>        my @nodes = $group-&gt;nodes();
</pre>
<p>Returns a list of all node objects that belong to this group.</p> <h3><b>edges()</b></h3>
<pre>        my @edges = $group-&gt;edges();
</pre>
<p>Returns a list of all edge objects that lead to or from this group.</p>
<p>Note: This does <b>not</b> return edges between nodes that are inside the group, for this see <b>edges_within()</b>.</p> <h3><b>edges_within()</b></h3>
<pre>        my @edges_within = $group-&gt;edges_within();
</pre>
<p>Returns a list of all edge objects that are <i>inside</i> this group, in arbitrary order. Edges are automatically considered <i>inside</i> a group if their starting and ending node both are in the same group.</p>
<p>Note: This does <b>not</b> return edges between this group and other groups, nor edges between this group and nodes outside this group, for this see <b>edges()</b>.</p> <h3><b>groups()</b></h3>
<pre>        my @groups = $group-&gt;groups();
</pre>
<p>Returns the contained groups of this group as Graph::Easy::Group objects, in arbitrary order.</p> <h3><b>groups_within()</b></h3>
<pre>        # equivalent to $group-&gt;groups():
        my @groups = $group-&gt;groups_within();           # all
        my @toplevel_groups = $group-&gt;groups_within(0); # level 0 only
</pre>
<p>Return the groups that are inside this group, up to the specified level, in arbitrary order.</p>
<p>The default level is -1, indicating no bounds and thus all contained groups are returned.</p>
<p>A level of 0 means only the direct children, and hence only the toplevel groups will be returned. A level 1 means the toplevel groups and their toplevel children, and so on.</p> <h3><b>as_txt()</b></h3>
<pre>        my $txt = $group-&gt;as_txt();
</pre>
<p>Returns the group as Graph::Easy textual description.</p> <h3><b>_find_label_cell()</b></h3>
<pre>        $group-&gt;_find_label_cell();
</pre>
<p>Called by the layouter once for each group. Goes through all cells of this group and finds one where to attach the label to. Internal usage only.</p> <h3><b>get_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all effective attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance and default values.</p>
<p>See also <b>raw_attributes()</b>.</p> <h3><b>raw_attributes()</b></h3>
<pre>        my $att = $object-&gt;get_attributes();
</pre>
<p>Return all set attributes on this object (graph/node/group/edge) as an anonymous hash ref. This respects inheritance, but does not include default values for unset attributes.</p>
<p>See also <b>get_attributes()</b>.</p> <h3>attribute related methods</h3>
<p>You can call all the various attribute related methods like &quot;set_attribute()&quot;, &quot;get_attribute()&quot;, etc. on a group, too. For example:</p>

<pre>        $group-&gt;set_attribute('label', 'by train');
        my $attr = $group-&gt;get_attributes();
</pre>
<p>You can find more documentation in Graph::Easy.</p> <h3><b>layout()</b></h3>
<p>This routine should not be called on groups, it only works on the graph itself.</p> <h3><b>shape()</b></h3>
<pre>        my $shape = $group-&gt;shape();
</pre>
<p>Returns the shape of the group as string.</p> <h3><b>has_as_successor()</b></h3>
<pre>        if ($group-&gt;has_as_successor($other))
          {
          ...
          }
</pre>
<p>Returns true if $other (a node or group) is a successor of this group, e.g. if there is an edge leading from this group to $other.</p> <h3><b>has_as_predecessor()</b></h3>
<pre>        if ($group-&gt;has_as_predecessor($other))
          {
          ...
          }
</pre>
<p>Returns true if the group has $other (a group or node) as predecessor, that is if there is an edge leading from $other to this group.</p> <h3><b>root_node()</b></h3>
<pre>        my $root = $group-&gt;root_node();
</pre>
<p>Return the root node as Graph::Easy::Node object, if it was set with the 'root' attribute.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy, Graph::Easy::Node, Graph::Easy::Manual.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2008 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for more details.</p>
