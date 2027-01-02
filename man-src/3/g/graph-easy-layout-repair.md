---
title: "Graph::Easy::Layout::Repair(3)"
name: "graph-easy-layout-repair"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-easy-layout-repair/"
description: "Graph::Easy::Layout::Repair – Repair spliced layout with group cells"
---

<p>Graph::Easy::Layout::Repair – Repair spliced layout with group cells</p> <h2>SYNOPSIS</h2>
<pre><code>        use Graph::Easy;
        my $graph = Graph::Easy-&gt;new();
        my $bonn = Graph::Easy::Node-&gt;new(
                name =&gt; 'Bonn',
        );
        my $berlin = Graph::Easy::Node-&gt;new(
                name =&gt; 'Berlin',
        );
        $graph-&gt;add_edge ($bonn, $berlin);
        $graph-&gt;layout();
        print $graph-&gt;as_ascii( );
        # prints:
        # +------+     +--------+
        # | Bonn | --&gt; | Berlin |
        # +------+     +--------+</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Graph::Easy::Layout::Repair&quot; contains code that can splice in group cells into a layout, as well as repair the layout after that step.</p>
<p>It is part of Graph::Easy and used automatically.</p> <h2>METHODS</h2>
<p>&quot;Graph::Easy::Layout&quot; injects the following methods into the &quot;Graph::Easy&quot; namespace:</p> <h3><b>_edges_into_groups()</b></h3>
<p>Put the edges into the appropriate group and class.</p> <h3><b>_assign_ranks()</b></h3>
<pre>        $graph-&gt;_assign_ranks();
</pre> <h3><b>_repair_nodes()</b></h3>
<p>Splicing the rows/columns to add filler cells will have torn holes into multi-edges nodes, so we insert additional filler cells to repair this.</p> <h3><b>_splice_edges()</b></h3>
<p>Splicing the rows/columns to add filler cells might have torn holes into multi-celled edges, so we splice these together again.</p> <h3><b>_repair_edges()</b></h3>
<p>Splicing the rows/columns to add filler cells might have put &quot;holes&quot; between an edge start/end and the node cell it points to. This routine fixes this problem by extending the edge by one cell if necessary.</p> <h3><b>_fill_group_cells()</b></h3>
<p>After doing a &quot;layout()&quot;, we need to add the group to each cell based on what group the nearest node is in.</p>
<p>This routine will also find the label cell for each group, and repair edge/node damage done by the splicing.</p> <h2>EXPORT</h2>
<p>Exports nothing.</p> <h2>SEE ALSO</h2>
<p>Graph::Easy.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2004 - 2007 by Tels &lt;http://bloodgate.com&gt;</p>
<p>See the LICENSE file for information.</p>
