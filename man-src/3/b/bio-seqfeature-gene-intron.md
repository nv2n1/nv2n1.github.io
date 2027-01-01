---
title: "Bio::SeqFeature::Gene::Intron(3)"
name: "bio-seqfeature-gene-intron"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-intron/"
description: "Bio::SeqFeature::Gene::Intron – An intron feature"
---

<p>Bio::SeqFeature::Gene::Intron – An intron feature</p> <h2>SYNOPSIS</h2>
<pre><code>Give standard usage here</code></pre><h2>DESCRIPTION</h2>
<p>Describe the object here</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - David Block</h2>
<p>Email dblock@gene.pbi.nrc.ca</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>upstream_Exon</h3>
<pre>  Title   : upstream_Exon 
  Usage   : $intron-&gt;upstream_Exon()
  Function: exon upstream of the intron 
  Returns : Bio::EnsEMBL::Exon
  Args    :
</pre> <h3>downstream_Exon</h3>
<pre>  Title   : downstream_Exon 
  Usage   : $intron-&gt;downstream_Exon()
  Function: exon downstream of the intron 
  Returns : Bio::EnsEMBL::Exon
  Args    :
</pre> <h3>phase</h3>
<pre>  Title   : phase 
  Usage   : $intron-&gt;phase()
  Function: returns the phase of the intron(where it interrupts the codon)  
  Returns : int(0,1,2)
  Args    :
</pre> <h3>acceptor_splice_site</h3>
<pre>  Title   : acceptor_splice_site 
  Usage   : $intron-&gt;acceptor_splice_site(21,3)
  Function: returns the sequence corresponding to the 
            consensus acceptor splice site. If start and
            end are provided, it will number of base pairs
            left and right of the canonical AG. Here 21 means
            21 bp into intron and 3 means 3 bp into the exon.
            --Intron--21----|AG|-3-----Exon
            Defaults to 21,3
  Returns : Bio::Seq
  Args    : start and end
</pre> <h3>donor_splice_site</h3>
<pre>  Title   : donor_splice_site 
  Usage   : $intron-&gt;donor_splice_site(3,6)
  Function: returns the sequence corresponding to the 
            consensus donor splice site. If start and
            end are provided, it will number of base pairs
            left and right of the canonical GT. Here 3 means
            3 bp into exon and 6 means 6 bp into the intron.
            --Exon-3--|GT|-6----Intron-
            Defaults to 3,6
  Returns : Bio::Seq
  Args    : start and end
</pre>
