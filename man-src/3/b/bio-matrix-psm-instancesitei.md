---
title: "Bio::Matrix::PSM::InstanceSiteI(3)"
name: "bio-matrix-psm-instancesitei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-instancesitei/"
description: "Bio::Matrix::PSM::InstanceSiteI – InstanceSite interface, holds an instance of a PSM"
---

<p>Bio::Matrix::PSM::InstanceSiteI – InstanceSite interface, holds an instance of a PSM</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::PSM::InstanceSite;
  #Y ou can get an InstanceSite object either from a file:
  my ($instances,$matrix)=$SomePSMFile-&gt;parse_next;
  #or from memory
  my %params=(seq       =&gt; 'TATAAT',
              id        =&gt; "TATAbox1", 
              accession =&gt; 'ENSG00000122304', 
              mid       =&gt; 'TB1',
              desc      =&gt; 'TATA box, experimentally verified in PRM1 gene',
              relpos    =&gt; -35);</code></pre><h2>DESCRIPTION</h2>
<p>Abstract interface to PSM site occurrence (PSM sequence match). InstanceSite objects may be used to describe a PSM (See Bio::Matrix::PSM::SiteMatrix) sequence matches. The usual characteristic of such a match is sequence coordinates, score, sequence and sequence (gene) identifier- accession number or other id. This object inherits from Bio::LocatableSeq (which defines the real sequence) and might hold a SiteMatrix object, used to detect the CRE (cis-regulatory element), or created from this CRE. While the documentation states that the motif id and gene id (accession) combination should be unique, this is not entirely true- there might be more than one occurrence of the same cis-regulatory element in the upstream region of the same gene. Therefore relpos would be the third element to create a really unique combination.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Stefan Kirov</h2>
<p>Email skirov@utk.edu</p> <h2>SEE ALSO</h2>
<p>Bio::Matrix::PSM::SiteMatrix, Bio::Matrix::PSM::Psm, Bio::Matrix::PSM::IO</p> <h2>APPENDIX</h2> <h3>mid</h3>
<pre> Title   : mid
 Usage   : my $mid=$instance-&gt;mid;
 Function: Get/Set the motif id
 Throws  :
 Returns : scalar
 Args    : scalar
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : my $score=$instance-&gt;score;
 Function: Get/Set the score (mismatches) between the instance and the attached (or
            initial) PSM
 Throws  :
 Returns : real number
 Args    : real number
</pre> <h3>start</h3>
<pre> Title   : start
 Usage   : my $start=$instance-&gt;start;
 Function: Get/Set the position of the instance on the sequence used
 Throws  :
 Returns : integer
 Args    : integer
</pre> <h3>relpos</h3>
<pre> Title   : relpos
 Usage   : my $seqpos=$instance-&gt;relpos;
 Function: Get/Set the relative position of the instance with respect to the transcription start
            site (if known). Can and usually is negative.
 Throws  :
 Returns : integer
 Args    : integer
</pre> <h3>minstance</h3>
<pre> Title   : minstance
 Usage   : my $minstance=$misntance-&gt;score;
 Function: Get/Set the unique identifier- sequence id/motif id, for example PRM1_TATAbox.
          Not necessarily human readable.
 Throws  :
 Returns : string
 Args    : string
</pre>
