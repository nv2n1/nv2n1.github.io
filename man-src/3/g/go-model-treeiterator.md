---
title: "GO::Model::TreeIterator(3)"
name: "go-model-treeiterator"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-treeiterator/"
description: "GO::Model::TreeIterator – This is a hack."
---

<pre>  GO::Model::GraphIterator - wraps GO::Model::GraphIterator
</pre>  <h2>DESCRIPTION</h2>
<p>This is a hack. It wraps GO::Model::GraphIterator and provides a tree like iteration, rather than a graph-like iteration.</p>
<p>This is done by giving TreeIterator a template array.</p>
<p>The array looks like this :</p>
<p>[ [3674, 'isa', 3673], [9277, 'isa', 5618] ]</p>
<p>3674 is selected iff it is the child of 3673. 9277 is selected iff it is the child of 5618.</p> <h3>order</h3>
<pre>  Usage   - $graphiter-&gt;order(&quot;breadth&quot;);
  Returns - string
  Args    - string
</pre>
<p>gets/sets traversal order; breadth or depth; default is depth</p> <h3>direction</h3>
<pre>  Usage   - $graphiter-&gt;direction(&quot;up&quot;);
  Returns - string
  Args    - string
</pre>
<p>gets/sets direction; default is &quot;down&quot;</p> <h3>reset_cursor</h3>
<pre>  Usage   -
  Returns - GO::Model::Term
  Args    -
</pre> <h3>next_node</h3>
<pre>  Usage   -
  Returns - GO::Model::Term
  Args    -
</pre> <h3>set_bootstrap_mode</h3>
<pre>  Usage   -
  Returns - 
  Args    -
</pre> <h3>get_bootstrap_mode</h3>
<pre>  Usage   -
  Returns - 
  Args    -
</pre> <h3>get_current_path</h3>
<pre>  Usage   -
  Returns - array ref
  Args    - none
</pre> <h3>next_node_instance</h3>
<pre>  Usage   -
  Returns - GO::Model::GraphNodeInstance
  Args    -
</pre>
