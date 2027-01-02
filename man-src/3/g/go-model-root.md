---
title: "GO::Model::Root(3)"
name: "go-model-root"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-root/"
description: "GO::Model::Root – base class for all GO::Model objects"
---

<pre>  GO::Model::Root - base class for all GO::Model objects
</pre> <h2>DESCRIPTION</h2>
<p>base class for all GO::Model objects</p> <h2>Constructors</h2> <h3>new</h3>
<p>Constructor: Basically just calls _initialize(). Most subclasses should not need to override new, but instead should override _initialize().</p>
<p>If _initialize() fails , the procedure will die</p>
<p>WARNING: This procedure will die if initialization is unsuccessful. Use an eval statement to catch such exceptions.</p> <h3>obj_factory</h3>
<pre>  Usage   - $obj-&gt;obj_factory-&gt;create_new_term_object($h);
  Alias   - apph
  Returns - L&lt;GO::ObjFactory&gt;
  Args    - none
</pre> <h3>sprint_self</h3>
<p>Prints out a description of the object to a string.</p> <h3>dump</h3>
<p>dumps the object (can be read back in with eval)</p> <h3>namespace</h3>
<pre>  Usage   - print $term-&gt;namespace();     # getting the type
  Usage   - $term-&gt;namespace(&quot;molecular_function&quot;); # setting the type
  Alias   - type
  Alias   - term_type
  Alias   - category
  Alias   - ontology
  Returns - string representing type
  Args    - string represnting type [optional]
</pre>
<p>The OBO namespace for the GO::Model::Term or GO::Model::Relationship</p> <h3>_cleanup</h3>
<p>Called at object destruction time. Should be overridden to perform cleanup tasks.</p>
