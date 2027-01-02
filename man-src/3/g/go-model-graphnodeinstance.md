---
title: "GO::Model::GraphNodeInstance(3)"
name: "go-model-graphnodeinstance"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-graphnodeinstance/"
description: "GO::Model::GraphNodeInstance – a graph node located in a tree"
---

<p>GO::Model::GraphNodeInstance – a graph node located in a tree</p> <h2>SYNOPSIS</h2>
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
  }</code></pre><h2>DESCRIPTION</h2>
<p>see GO::Model::Graph</p> <h3>term</h3>
<pre>  Usage   - 
  Returns - GO::Model::Term 
  Args    -
</pre>
<p>see GO::Model::Term</p> <h3>depth</h3>
<pre>  Usage   - 
  Returns - int
  Args    -
</pre> <h3>parent_rel</h3>
<pre>  Usage   - 
  Returns - GO::Model::Relationship
  Args    -
</pre>
<p>see GO::Model::Relationship</p>
