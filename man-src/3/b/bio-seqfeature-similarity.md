---
title: "Bio::SeqFeature::Similarity(3)"
name: "bio-seqfeature-similarity"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-similarity/"
description: "Bio::SeqFeature::Similarity – A sequence feature based on similarity"
---

<p>Bio::SeqFeature::Similarity – A sequence feature based on similarity</p> <h2>SYNOPSIS</h2>
<pre><code>    # obtain a similarity feature somehow
    print "significance: ", $sim_fea-&gt;significance(), "\n";
    print "bit score: ", $sim_fea-&gt;bits(), "\n";
    print "score: ", $sim_fea-&gt;score(), "\n";
    print "fraction of identical residues: ", $sim_fea-&gt;frac_identical(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module is basically a sequence features based on similarity, and therefore has support for measures assessing the similarity.</p>
<p>Everything else is inherited from Bio::SeqFeature::Generic.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp@gmx.net or hilmar.lapp@pharma.novartis.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $evalue = $obj-&gt;significance();
           $obj-&gt;significance($evalue);
 Function: 
 Returns : 
 Args    :
</pre> <h3>bits</h3>
<pre> Title   : bits
 Usage   : $bits = $obj-&gt;bits();
           $obj-&gt;bits($value);
 Function: 
 Returns : 
 Args    :
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : $fracid = $obj-&gt;frac_identical();
           $obj-&gt;frac_identical($value);
 Function: 
 Returns : 
 Args    :
</pre> <h3>seqlength</h3>
<pre> Title   : seqlength
 Usage   : $len = $obj-&gt;seqlength();
           $obj-&gt;seqlength($len);
 Function: 
 Returns : 
 Args    :
</pre> <h3>seqdesc</h3>
<pre> Title   : seqdesc
 Usage   : $desc = $obj-&gt;seqdesc();
           $obj-&gt;seqdesc($desc);
 Function: At present this method is a shorthand for 
           $obj-&gt;annotation()-&gt;description().
           Note that this is not stored in the tag system and hence will
           not be included in the return value of gff_string().
 Returns : 
 Args    :
</pre>
