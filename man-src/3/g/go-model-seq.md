---
title: "GO::Model::Seq(3)"
name: "go-model-seq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-model-seq/"
description: "GO::Model::Seq – represents a biological sequence; uses the bioperl Bio::PrimarySeq class"
---

<pre>  GO::Model::Seq - biological sequence
</pre> <h2>SYNOPSIS</h2>
<pre><code>    print $gene_product-&gt;seq-&gt;seq;</code></pre><h2>DESCRIPTION</h2>
<p>represents a biological sequence; uses the bioperl Bio::PrimarySeq class</p>
<p>any call that you can do on a bioperl sequence object, you can do here, with the addition of the calls below</p>
<p>to get bioperl, see http://www.bioperl.org</p> <h3>pseq</h3>
<pre>  Usage   -
  Returns - Bio::PrimarySeq
  Args    -
</pre> <h3>md5checksum</h3>
<pre>  Usage   - my $md5 = $seq-&gt;md5checksum() OR $seq-&gt;md5checksum($md5)
  Returns - 32 char hex string
  Args    - 32 char hex string [optional]
</pre>
<p>checksum for seq - easy way to check if it has been changed etc</p>
<p>(requires Digest::MD5 module from CPAN)</p> <h3>to_fasta</h3>
<pre>  Usage   -
  Returns -
  Args    -
</pre> <h3>add_xref</h3>
<pre>  - Usage : $term-&gt;add_xref($xref);
  - Args  : GO::Term::Xref
</pre>
