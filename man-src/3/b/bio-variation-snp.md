---
title: "Bio::Variation::SNP(3)"
name: "bio-variation-snp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-variation-snp/"
description: "Bio::Variation::SNP – submitted SNP"
---

<p>Bio::Variation::SNP – submitted SNP</p> <h2>SYNOPSIS</h2>
<pre><code>  $SNP = Bio::Variation::SNP-&gt;new ();</code></pre><h2>DESCRIPTION</h2>
<p>Inherits from Bio::Variation::SeqDiff and Bio::Variation::Allele, with additional methods that are (db)SNP specific (ie, refSNP/subSNP IDs, batch IDs, validation methods).</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Allen Day &lt;allenday@ucla.edu&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get/set-able methods</h3>
<pre> Usage   : $is = $snp-&gt;method()
 Function: for getting/setting attributes
 Returns : a value.  probably a scalar.
 Args    : if you're trying to set an attribute, pass in the new value.
 Methods:
 --------
 id
 type
 observed
 seq_5
 seq_3
 ncbi_build
 ncbi_chr_hits
 ncbi_ctg_hits
 ncbi_seq_loc
 ucsc_build 
 ucsc_chr_hits
 ucsc_ctg_hits
 heterozygous
 heterozygous_SE
 validated
 genotype
 handle
 batch_id
 method
 locus_id
 symbol
 mrna
 protein
 functional_class
</pre> <h3>is_subsnp</h3>
<pre> Title   : is_subsnp
 Usage   : $is = $snp-&gt;is_subsnp()
 Function: returns 1 if $snp is a subSNP
 Returns : 1 or undef
 Args    : NONE
</pre> <h3>subsnp</h3>
<pre> Title   : subsnp
 Usage   : $subsnp = $snp-&gt;subsnp()
 Function: returns the currently active subSNP of $snp
 Returns : Bio::Variation::SNP
 Args    : NONE
</pre> <h3>add_subsnp</h3>
<pre> Title   : add_subsnp
 Usage   : $subsnp = $snp-&gt;add_subsnp()
 Function: pushes the previous value returned by subsnp() onto a stack,
           accessible with each_subsnp().
           Sets return value of subsnp() to a new Bio::Variation::SNP
           object, and returns that object.
 Returns : Bio::Varitiation::SNP
 Args    : NONE
</pre> <h3>each_subsnp</h3>
<pre> Title   : each_subsnp
 Usage   : @subsnps = $snp-&gt;each_subsnp()
 Function: returns a list of the subSNPs of a refSNP
 Returns : list
 Args    : NONE
</pre>
