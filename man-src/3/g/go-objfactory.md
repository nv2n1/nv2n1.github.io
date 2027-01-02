---
title: "GO::ObjFactory(3)"
name: "go-objfactory"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-objfactory/"
description: "GO::ObjFactory – You only need to be aware of this class if you are generating new objects."
---

<pre>  GO::ObjFactory     - GO Object Factory
</pre> <h2>SYNOPSIS</h2>
<pre><code>You should not use this method directly</code></pre><h2>DESCRIPTION</h2>
<p>You only need to be aware of this class if you are generating new objects. You should not directly create objects like this:</p>

<pre>  $term = GO::Model::Term-&gt;new($h);
</pre>
<p>Instead you should create them like this:</p>

<pre>  $fac = GO::ObjFactory-&gt;new();
  $term = $fac-&gt;create_term_obj($h);
</pre>
<p>Usually you do not need to instantiate a factory, as all objects created with a factory carry around a reference to that factory, so you can do this:</p>

<pre>  # $graph object was previously created via a factory
  $term = $graph-&gt;create_term_obj($h);
</pre>
<p>If you are only using the go-perl module, then factories do not buy you much. However, if you are also using go-db-perl and GO::AppHandle, then factories can be useful - all objects generated from the database will be attached to an AppHandle which means that &quot;lazy loading&quot; can be used. See GO::AppHandle in go-db-perl for details</p> <h3>create_term_obj</h3>
<pre>  Usage   - $term = $apph-&gt;create_term_obj;
  Returns - L&lt;GO::Model::Term&gt;
  Args    -
</pre> <h3>create_relationship_obj</h3>
<pre>  Usage   - $relationship = $apph-&gt;create_relationship_obj;
  Returns - L&lt;GO::Model::Relationship&gt;
  Args    -
</pre> <h3>create_xref_obj</h3>
<pre>  Usage   - $xref = $apph-&gt;create_xref_obj;
  Returns - L&lt;GO::Model::Xref&gt;
  Args    -
</pre> <h3>create_evidence_obj</h3>
<pre>  Usage   - $evidence = $apph-&gt;create_evidence_obj;
  Returns - L&lt;GO::Model::Evidence&gt;
  Args    -
</pre> <h3>create_seq_obj</h3>
<pre>  Usage   - $seq = $apph-&gt;create_seq_obj;
  Returns - L&lt;GO::Model::Seq&gt;
  Args    -
</pre> <h3>create_db_obj</h3>
<pre>  Usage   - $db = $apph-&gt;create_db_obj;
  Returns - L&lt;GO::Model::DB&gt;
  Args    -
</pre> <h3>create_association_obj</h3>
<pre>  Usage   - $association = $apph-&gt;create_association_obj;
  Returns - L&lt;GO::Model::Association&gt;
  Args    -
</pre> <h3>create_gene_product_obj</h3>
<pre>  Usage   - $gene_product = $apph-&gt;create_gene_product_obj;
  Synonym - create_product_obj
  Returns - L&lt;GO::Model::GeneProduct&gt;
  Args    -
</pre> <h3>create_species_obj</h3>
<pre>  Usage   - $species = $apph-&gt;create_species_obj;
  Returns - L&lt;GO::Model::Species&gt;
  Args    -
</pre> <h3>create_graph_obj</h3>
<pre>  Usage   - $graph = $apph-&gt;create_graph_obj;
  Returns - L&lt;GO::Model::Graph&gt;
  Args    -
</pre>
