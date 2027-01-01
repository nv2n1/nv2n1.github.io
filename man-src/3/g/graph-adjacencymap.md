---
title: "Graph::AdjacencyMap(3)"
name: "graph-adjacencymap"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graph-adjacencymap/"
description: "Graph::AdjacencyMap – map of graph vertices or edges"
---

<p>Graph::AdjacencyMap – map of graph vertices or edges</p> <h2>SYNOPSIS</h2>
<pre><code>    Internal.</code></pre><h2>DESCRIPTION</h2>
<p><b>This module is meant for internal use by the Graph module.</b></p> <h2>OBJECT METHODS</h2> <h3>del_path(\@seq)</h3>
<p>Delete a Map path.</p> <h3>del_path_by_multi_id(\@seq, $id)</h3>
<p>Delete a Map path by a multi(vertex) id.</p> <h3>get_multi_ids(\@seq)</h3>
<p>Return the multi ids.</p> <h3>has_path(\@seq)</h3>
<p>Returns the integer ID of the path, or undef if Map doesn't have it.</p> <h3>has_any_paths</h3>
<p>Return true if the Map has any paths, false if not.</p> <h3>has_path_by_multi_id(\@seq, $id)</h3>
<p>Return true if the Map has the path by a multi(vertex) id, false if not.</p> <h3>paths</h3>
<p>Return all the paths (left-hand sides) of the Map.</p> <h3>ids</h3>
<p>Return all the right-hand sides of the Map, unsorted.</p> <h3>set_paths(\@seq1, \@seq2, ...)</h3>
<pre>    @ids = set_paths($seq1, $seq2, ...)
</pre>
<p>Create/identify the path of &quot;$seq*&quot;. Returns the integer ID of each path. For arity other than 1, the sequence items must be integers. For arity 1, do not wrap the item in an array. For &quot;_UNORD&quot;, you must give the sequence already sorted.</p> <h3>set_path_by_multi_id(\@seq, $id)</h3>
<pre>    ($integer_ID, $multi_ID) = $m-&gt;set_path_by_multi_id(\@seq, $id)
</pre>
<p>Set the path in the Map by the multi id.</p> <h3>get_paths_by_ids([ \@idlist1, \@idlist2... ], $deep)</h3>
<p>Given an array-ref of array-refs of vertex IDs, returns a list of array-refs of vertex-names. This is to look up vertex paths for use in edges. Only useful for arity 1. The $deep option is useful with directed hyperedges.</p> <h3>get_ids_by_paths</h3>
<pre>    @ids = $m-&gt;get_ids_by_paths([ \@seq1, \@seq2... ], $ensure, 0);
    @id_lists = $m-&gt;get_ids_by_paths([ \@seq1, \@seq2... ], $ensure, 1);
</pre>
<p>This is to look up vertex IDs for use in edges. Only useful for arity 1. Given an array-ref of array-refs with paths, returns a list of IDs of existing paths.</p>
<p>If $ensure is true, will first create paths that do not already exist. If it is not, any non-existing paths will cause an empty list to be returned.</p>
<p>If $deep is true, each sequence will be treated as a list of paths, and IDs filled in for the return values. This can have a value up to 2.</p> <h3>rename_path($from, $to)</h3>
<p>Rename the path.</p> <h3>stringify</h3>
<p>Return a string describing the object in a human-friendly(ish) way.</p> <h3>successors</h3>
<pre>    @successors = $m-&gt;successors(@v)
</pre>
<p>Only valid for a map of arity other than 1.</p> <h3>predecessors</h3>
<pre>    @predecessors = $m-&gt;predecessors($v)
</pre>
<p>Only valid for a non-&quot;_UNORD&quot; map of arity other than 1.</p> <h3>paths_from</h3>
<pre>    @paths = $m-&gt;paths_from(@v)
</pre>
<p>Only valid for a map of arity other than 1.</p> <h3>paths_to</h3>
<pre>    @paths = $m-&gt;paths_to($v)
</pre>
<p>Only valid for a non-&quot;_UNORD&quot; map of arity other than 1.</p> <h3>has_successor</h3>
<pre>    $bool = $m-&gt;has_successor($u, $v)
</pre>
<p>Only valid for a map of arity other than 1.</p> <h3>reindex</h3>
<p>Will recreate the mapping from paths to indexes. Intended for use after a deep copy.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Jarkko Hietaniemi <i>jhi@iki.fi</i></p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p>
