---
title: "Bio::Tools::Prediction::Exon(3)"
name: "bio-tools-prediction-exon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-prediction-exon/"
description: "Bio::Tools::Prediction::Exon – A predicted exon feature"
---

<p>Bio::Tools::Prediction::Exon – A predicted exon feature</p> <h2>SYNOPSIS</h2>
<pre><code>  # See documentation of methods.</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing a predicted exon. This class actually inherits off Bio::SeqFeature::Gene::Exon and therefore has all that functionality (also implements Bio::SeqFeatureI), plus a few methods supporting predicted features, like various scores and a significance. Even though these were inspired by GenScan results, at least a subset should be generally useable for exon prediction results.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email hlapp-at-gmx.net</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>predicted_cds</h3>
<pre> Title   : predicted_cds
 Usage   : $predicted_cds_dna = $exon-&gt;predicted_cds();
           $exon-&gt;predicted_cds($predicted_cds_dna);
 Function: Get/Set the CDS (coding sequence) as predicted by a program.
           This method is independent of an attached_seq. There is no
           guarantee whatsoever that the returned CDS has anything to do
           (e.g., matches) with the sequence covered by the exons as annotated
           through this object.
 Example :
 Returns : A Bio::PrimarySeqI implementing object holding the DNA sequence
           defined as coding by a prediction of a program.
 Args    : On set, a Bio::PrimarySeqI implementing object holding the DNA 
           sequence defined as coding by a prediction of a program.
</pre> <h3>predicted_protein</h3>
<pre> Title   : predicted_protein
 Usage   : $predicted_protein_seq = $exon-&gt;predicted_protein();
           $exon-&gt;predicted_protein($predicted_protein_seq);
 Function: Get/Set the protein translation as predicted by a program.
           This method is independent of an attached_seq. There is no
           guarantee whatsoever that the returned translation has anything to
           do with the sequence covered by the exons as annotated
           through this object, or the sequence returned by predicted_cds(),
           although it should usually be just the standard translation.
 Example :
 Returns : A Bio::PrimarySeqI implementing object holding the protein 
           translation as predicted by a program.
 Args    : On set, a Bio::PrimarySeqI implementing object holding the protein 
           translation as predicted by a program.
</pre> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $evalue = $obj-&gt;significance();
           $obj-&gt;significance($evalue);
 Function: 
 Returns : 
 Args    :
</pre> <h3>start_signal_score</h3>
<pre> Title   : start_signal_score
 Usage   : $sc = $obj-&gt;start_signal_score();
           $obj-&gt;start_signal_score($evalue);
 Function: Get/Set a score for the exon start signal (acceptor splice site
           or initiation signal).
 Returns : 
 Args    :
</pre> <h3>end_signal_score</h3>
<pre> Title   : end_signal_score
 Usage   : $sc = $obj-&gt;end_signal_score();
           $obj-&gt;end_signal_score($evalue);
 Function: Get/Set a score for the exon end signal (donor splice site
           or termination signal).
 Returns : 
 Args    :
</pre> <h3>coding_signal_score</h3>
<pre> Title   : coding_signal_score
 Usage   : $sc = $obj-&gt;coding_signal_score();
           $obj-&gt;coding_signal_score($evalue);
 Function: Get/Set a score for the exon coding signal (e.g., coding potential).
 Returns : 
 Args    :
</pre>
