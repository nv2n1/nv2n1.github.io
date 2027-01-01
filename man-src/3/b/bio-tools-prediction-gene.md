---
title: "Bio::Tools::Prediction::Gene(3)"
name: "bio-tools-prediction-gene"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-prediction-gene/"
description: "Bio::Tools::Prediction::Gene – a predicted gene structure feature"
---

<p>Bio::Tools::Prediction::Gene – a predicted gene structure feature</p> <h2>SYNOPSIS</h2>
<pre><code>  #See documentation of methods.</code></pre><h2>DESCRIPTION</h2>
<p>A feature representing a predicted gene structure. This class actually inherits off Bio::SeqFeature::Gene::Transcript and therefore has all that functionality, plus a few methods supporting predicted sequence features, like a predicted CDS and a predicted translation.</p>
<p>Exons held by an instance of this class will usually be instances of Bio::Tools::Prediction::Exon, although they do not have to be. Refer to the documentation of the class that produced the instance.</p>
<p>Normally, you will not want to create an instance of this class yourself. Instead, classes representing the results of gene structure prediction programs will do that.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Hilmar Lapp</h2>
<p>Email hlapp-at-gmx.net or hilmar.lapp-at-pharma.novartis.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>predicted_cds</h3>
<pre> Title   : predicted_cds
 Usage   : $predicted_cds_dna = $gene-&gt;predicted_cds();
           $gene-&gt;predicted_cds($predicted_cds_dna);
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
 Usage   : $predicted_protein_seq = $gene-&gt;predicted_protein();
           $gene-&gt;predicted_protein($predicted_protein_seq);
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
</pre>
