---
title: "Graph::MoreUtils(3)"
name: "graph-moreutils"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-moreutils/"
description: "Graph::MoreUtils – utilities for graphs"
---

<p>Graph::MoreUtils – utilities for graphs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Graph::MoreUtils qw( line );
    use Graph::Undirected;
    my $G = Graph::Undirected-&gt;new;
    # Greate graph here
    # Get line graph for $G:
    my $L = line( $G );</code></pre><h3>&quot;SSSR( $graph, $max_depth )&quot;</h3><p>Finds the Smallest Set of Smallest Rings (SSSR) in Graph objects. Thus it should work with any Graph::Undirected object. The code is largely taken from the "cod-tools" package (&lt;https://wiki.crystallography.net/cod-tools/&gt;).</p><p>The algorithm returns a superset of minimum cycle basis of a graph in order to produce deterministic results. As a result it does not succumb to the counterexample of oxabicyclo[2.2.2]octane (&lt;https://depth-first.com/articles/2020/08/31/a-smallest-set-of-smallest-rings/&gt;, section "SSSR and Uniqueness"). The algorithm has means to control the maximum size of rings included in the SSSR to reduce its complexity. The default value of "undef" stands for no limit.</p><h3>&quot;graph_replace( $graph, $new, @old )&quot;</h3><p>Replaces one or more vertices (@old) in the graph with a given one ($new). All edges between the replaced vertices are removed and all edges with other vertices become a reconnected to the new one.</p><h3>line( $graph )</h3><p>Generates line graphs for Graph objects. Line graph is constructed nondestructively and returned from the call. Both simple and multiedged, undirected and directed graphs are supported.</p><p>Call accepts additional options hash. Currently only one option is supported, "loop_end_vertices", which treats the input graph as having self-loops on pendant vertices, that is, increasing the degrees of vertices having degrees of 1. Thus they are not "lost" during line graph construction. In the resulting line graph these self-loops are represented as instances of Graph::MoreUtils::Line::SelfLoopVertex. This does not work with directed graphs yet.</p><h3>smooth( $graph )</h3><p>Smooths the given graph by collating vertices of degree 2.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Andrius Merkys, &lt;merkys@cpan.org&gt;</p>
