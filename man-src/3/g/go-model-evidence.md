---
title: "GO::Model::Evidence(3)"
name: "go-model-evidence"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-evidence/"
description: "GO::Model::Evidence – evidence for an association"
---

<pre>  GO::Model::Evidence - evidence for an association
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $ev_l = $association-&gt;evidence_list;
  foreach my $ev (@$ev_l) {
    print "Evidence for association %s : %s\n",
      $association-&gt;gene_product-&gt;symbol,
      $ev-&gt;code;
  }</code></pre><h2>DESCRIPTION</h2>
<p>evidence for an association</p>
<p>see http://www.geneontology.org/GO.evidence.html for a list of evidence codes</p> <h3>code</h3>
<pre>  Usage   - $ev-&gt;code(&quot;IEA&quot;);
  Returns -
  Args    -
</pre>
<p>gets/sets the evidence code</p>
<p>see http://www.geneontology.org/GO.evidence.html</p> <h3>seq_acc</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>gets/sets the sequence accesion GO::Model::Xref</p>
<p>ALPHA CODE - API may change</p>
<p>used to set the GO::Model::Xref list from a text string. eg</p>

<pre>  $ev-&gt;seq_acc(&quot;SGD:RRP41; SGDID:L0003550&quot;);
</pre>
<p>will actually add two GO::Model::Xref objects</p>
<p>This method doesn't really belong in the GO::Model::* hierarchy as it contains parsing code. Its a minor hack mainly due to the fact that this data is still denormalized in the database.</p> <h3>add_seq_xref</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>equivalent to WITH column in gene_association files, and evidence_dbxref tables in db</p> <h3>add_pub_xref</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>xref</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>gets/sets the literature or sequence reference GO::Model::Xref</p>
<p>NOTE: at some point we may want to deprecate this method and persuade API client code to call</p>

<pre>  $ev-&gt;literature_xref
</pre>
<p>instead, to make explicit the fact that this is a literature reference as opposed to a sequence reference</p> <h3>xref_list</h3>
<pre>  Usage   -
  Returns - GO::Model::Xref listref
  Args    -
</pre>
<p>returns all (sequence and literature) references</p> <h3>xref</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre>
<p>deprecated - sets first pub_xref_list</p> <h3>valid_codes</h3>
<pre>  Usage   - print join(&quot;; &quot;, GO::Model::Evidence-&gt;valid_codes);
  Returns - string array
  Args    -
</pre>
<p>list of valid evidence codes</p>
