---
title: "GO::Model::Path(3)"
name: "go-model-path"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-path/"
description: "GO::Model::Path – represents a path between two nodes in a graph"
---

<pre>  GO::Model::Path -  path between two nodes
</pre>  <h2>DESCRIPTION</h2>
<p>represents a path between two nodes in a graph</p>

<pre>  TODO: have the path be built of relationships rather than terms, so
  we can get the edgetypes in here
</pre> <h3>link_list</h3>
<pre>  Usage   -
  Returns - arrayref of alternating type, GO::Model::Term
  Args    -
</pre> <h3>term_list</h3>
<pre>  Usage   -
  Returns - arrayref of GO::Model::Term
  Args    -
</pre>
<p>gets/sets an ordered list of terms in the path</p>
<p>GO::Model::Term</p> <h3>length</h3>
<pre>  Usage   - print $path-&gt;length
  Returns - int
  Args    -
</pre> <h3>to_text</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>duplicate</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
