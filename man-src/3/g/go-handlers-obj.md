---
title: "GO::Handlers::obj(3)"
name: "go-handlers-obj"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-handlers-obj/"
description: "GO::Handlers::obj"
---

<pre>  GO::Handlers::obj     - parses GO files into GO object model
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use GO::Handlers::obj</code></pre> <h2>PUBLIC METHODS</h2> <h3>graph</h3>
<pre>  Usage   - my $terms = $obj_handler-&gt;graph-&gt;get_all_terms;
  Synonym - g
  Synonym - ontology
  Returns - GO::Model::Graph object
  Args    -
</pre>
<p>as files are parsed, objects are created; depending on what kind of datatype is being parsed, the classes of the created objects will be different - eg GO::Model::Term, GO::Model::Association etc</p>
<p>the way to access all of these is through the top level graph object</p>
<p>eg</p>

<pre>  $parser = GO::Parser-&gt;new({handler=&gt;'obj'});
  $parser-&gt;parse(@files);
  my $graph = $parser-&gt;graph;
</pre>
