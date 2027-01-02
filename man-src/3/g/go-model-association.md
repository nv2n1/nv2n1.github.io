---
title: "GO::Model::Association(3)"
name: "go-model-association"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-association/"
description: "GO::Model::Association – Represents an association between a GO term (GO::Model::Term) and a gene product (GO::Model::GeneProduct)"
---

<pre>  GO::Model::Association - association between a GO term and a gene product
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # print all gene products associated with a GO::Model::Term
  my $assoc_l = $term-&gt;association_list;
  foreach my $assoc (@$assoc_l) {
    printf "gene product:%s %s %s (evidence: %s)\n",
      $assoc-&gt;gene_product-&gt;symbol,
      $assoc-&gt;is_not ? "IS NOT" : "IS",
      $term-&gt;name,
      map {$_-&gt;code} @{$assoc-&gt;evidence_list};
  }</code></pre><h2>DESCRIPTION</h2>
<p>Represents an association between a GO term (GO::Model::Term) and a gene product (GO::Model::GeneProduct)</p> <h3>go_public_acc</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>add_evidence</h3>
<pre>  Usage   - $assoc-&gt;add_evidence($my_evid);
  Returns -
  Args    - GO::Model::Evidence
</pre> <h3>evidence_list</h3>
<pre>  Usage   - my $ev_l = $assoc-&gt;evidence_list;
  Returns -
  Args    -
</pre>
<p>gets/sets arrayref of GO::Model::Evidence</p> <h3>evidence_as_str</h3>
<pre>  Usage   - print $assoc-&gt;evidence_as_str
  Usage   - print $assoc-&gt;evidence_as_str(1); #verbose
  Returns -
  Args    - verbose
</pre>
<p>concatenates evcodes together, for display</p> <h3>has_evcode</h3>
<pre>  Usage   - if $assoc-&gt;has_evcode(&quot;IEA&quot;);
  Returns - boolean
  Args    - evcode [string]
</pre> <h3>remove_evcode</h3>
<pre>  Usage   - $assoc-&gt;remove_evcode(&quot;IEA&quot;);
  Returns - 
  Args    - evcode [string]
</pre>
<p>removes all evidence of the specified type from the association; useful for filtering</p> <h3>evidence_score</h3>
<pre>  Usage   - my $score = $assoc-&gt;evidence_score
  Returns - 0 &lt;= float &lt;= 1
  Args    -
</pre>
<p>returns a score for the association based on the evidence;</p>
<p>This is an EXPERIMENTAL method; it may be removed in future versions.</p>
<p>The evidence fields can be thought of in a loose hierarchy:</p>
<p>TAS <br/> IDA <br/> IMP/IGI/IPI <br/> ISS <br/> NAS</p>
<p>see http://www.geneontology.org/GO.evidence.html</p> <h3>gene_product</h3>
<pre>  Usage   - my $gp = $assoc-&gt;gene_product
  Returns -
  Args    -
</pre>
<p>gets sets GO::Model::GeneProduct</p> <h3>assigned_by</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>is_not</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>gets/sets boolean representing whether this relationship is negated</p> <h3>assocdate</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>assocdate</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>gets/sets integer representing the date of the association (YYYYMMDD format)</p> <h3>role_group</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>gets/sets integer to indicate which associations go together</p>
