---
title: "GO::Model::GraphIterator(3)"
name: "go-model-graphiterator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-graphiterator/"
description: "GO::Model::GraphIterator"
---

<pre>  GO::Model::GraphIterator - Graph iterator
</pre> <h2>SYNOPSIS</h2>
<pre><code>  $it = $graph-&gt;create_iterator;
  # returns a GO::Model::GraphIterator object
  while (my $ni = $it-&gt;next_node_instance) {
    $depth = $ni-&gt;depth;
    $term = $ni-&gt;term;
    $reltype = $ni-&gt;parent_rel-&gt;type;
    printf 
      "%s %8s Term = %s (%s)  // depth=%d\n",
          "----" x $depth,
          $reltype,
          $term-&gt;name,
          $term-&gt;public_acc,
          $depth;
  }</code></pre> <h2>SEE ALSO</h2>
<p>GO::Model::Graph</p>
<p>GO::Model::GraphNodeInstance</p> <h3>order</h3>
<pre>  Usage   - $graphiter-&gt;order(&quot;breadth&quot;);
  Returns - string
  Args    - string
</pre>
<p>gets/sets traversal order; breadth or depth; default is depth</p> <h3>direction</h3>
<pre>  Usage   - $graphiter-&gt;direction(&quot;up&quot;);
  Returns - string
  Args    - string
</pre>
<p>gets/sets direction; default is &quot;down&quot;</p> <h3>compact</h3>
<pre>  Usage   - $graphiter-&gt;compact(1);
  Returns - bool
  Args    - bool
</pre>
<p>set this if you don't want relationships to be traversed twice; this gives a more compact tree representation of the graph</p> <h3>reltype_filter</h3>
<pre>  Usage   - $graphiter-&gt;reltype_filter(qw(is_a part_of))
  Returns - array
  Args    - array
</pre>
<p>by default, all relationship types are treated as transitive, and will be traversed by the iterator</p>
<p>sometimes you don't want to traverse all relations, even if they are transitive. For example, when answering the query &quot;find all genes expressed in the embryo&quot; you way want subtypes of embryo and parts of the embryo but not things that develop_from the embryo.</p>
<p>For more details, see &lt;http://sourceforge.net/mailarchive/forum.php?thread_id=9448679&amp;forum_id=43082&gt;</p> <h3>reset_cursor</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>next_node</h3>
<pre>  Usage   -
  Returns - GO::Model::Term
  Args    -
</pre> <h3>next_node_instance</h3>
<pre>  Usage   -
  Returns - GO::Model::GraphNodeInstance
  Args    -
</pre> <h3>flatten</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>_sortby_pos_in_list</h3>
<p>Careful, this sort function work on Term objects, not GraphNodeInstance objects. Comparison is done by the name of the term.</p>
