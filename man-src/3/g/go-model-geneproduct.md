---
title: "GO::Model::GeneProduct(3)"
name: "go-model-geneproduct"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-geneproduct/"
description: "GO::Model::GeneProduct – represents a gene product in a particular species (this will effectively always be referred to implicitly by the gene symbol even though a gene may have >1 product)"
---

<pre>  GO::Model::GeneProduct - gene product in a particular species
</pre> <h2>DESCRIPTION</h2>
<p>represents a gene product in a particular species (this will effectively always be referred to implicitly by the gene symbol even though a gene may have &gt;1 product)</p> <h3>acc</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>symbol</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>type</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>full_name</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>as_str</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>add_synonym</h3> <h3>synonym_list</h3>
<p>accessor: gets/set list of synonyms [array reference]</p> <h3>speciesdb</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>add_seq</h3>
<pre>  Usage   -
  Returns -
  Args    - GO::Model::Seq
</pre> <h3>seq_list</h3>
<pre>  Usage   -
  Returns - GO::Model::Seq listref
  Args    -
</pre> <h3>seq</h3>
<pre>  Usage   -
  Returns - GO::Model::Seq
  Args    -
</pre>
<p>returns representative sequence object for this product</p> <h3>properties</h3>
<pre>  Usage   -
  Returns - hashref
  Args    - hashref
</pre> <h3>set_property</h3>
<pre>  Usage   - $sf-&gt;set_property(&quot;wibble&quot;, &quot;on&quot;);
  Returns -
  Args    - property key, property scalar
</pre>
<p>note: the property is assumed to be multivalued, therefore <br/> $sf-&gt;set_property($k, $scalar) will add to the array, and <br/> $sf-&gt;set_property($k, $arrayref) will set the array</p> <h3>get_property</h3>
<pre>  Usage   -
  Returns - first element of the property
  Args    - property key
</pre> <h3>get_property_list</h3>
<pre>  Usage   -
  Returns - the property arrayref
  Args    - property key
</pre> <h3>to_fasta</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>returns the longest seq by default</p>
