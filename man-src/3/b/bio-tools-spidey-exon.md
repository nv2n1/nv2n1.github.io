---
title: "Bio::Tools::Spidey::Exon(3)"
name: "bio-tools-spidey-exon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-spidey-exon/"
description: "Bio::Tools::Spidey::Exon – A single exon determined by an alignment"
---

<p>Bio::Tools::Spidey::Exon – A single exon determined by an alignment</p> <h2>SYNOPSIS</h2>
<pre><code>  # See Bio::Tools::Spidey::Results for a description of the context.
  # an instance of this class is-a Bio::SeqFeature::SimilarityPair
  # coordinates of the exon (recommended way):
  print "exon from ", $exon-&gt;start(),
        " to ", $exon-&gt;end(), "\n";
  # the same (feature1() inherited from Bio::SeqFeature::FeaturePair)
  print "exon from ", $exon-&gt;feature1()-&gt;start(),
        " to ", $exon-&gt;feature1()-&gt;end(), "\n";
  # also the same (query() inherited from Bio::SeqFeature::SimilarityPair):
  print "exon from ", $exon-&gt;query()-&gt;start(),
        " to ", $exon-&gt;query()-&gt;end(), "\n";
  # coordinates on the matching EST (recommended way):
  print "matches on EST from ", $exon-&gt;est_hit()-&gt;start(),
        " to ", $exon-&gt;est_hit()-&gt;end(), "\n";
  # the same (feature2() inherited from Bio::SeqFeature::FeaturePair)
  print "matches on EST from ", $exon-&gt;feature2()-&gt;start(),
        " to ", $exon-&gt;feature2()-&gt;end(), "\n";
  # also the same (subject() inherited from Bio::SeqFeature::SimilarityPair):
  print "exon from ", $exon-&gt;subject()-&gt;start(),
        " to ", $exon-&gt;subject()-&gt;end(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class inherits from Bio::SeqFeature::SimilarityPair and represents an exon on a genomic sequence determined by similarity, that is, by aligning an EST sequence (using Spidey in this case). Consequently, the notion of query and subject is always from the perspective of the genomic sequence: query refers to the genomic seq, subject to the aligned EST hit. Because of this, $exon-&gt;<b>start()</b>, $exon-&gt;<b>end()</b> etc will always return what you expect.</p>
<p>To get the coordinates on the matching EST, refer to the properties of the feature returned by est_hit().</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ryan Golhar</h2>
<p>Email golharam@umdnj.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>percentage_id</h3>
<pre> Title   : percentage_id
 Usage   : $obj-&gt;percentage_id
 Function: This is the percent id as reported by Spidey
 Returns : value of percentage_id
 Args    :
</pre> <h3>est_hit</h3>
<pre> Title   : est_hit
 Usage   : $est_feature = $obj-&gt;est_hit();
 Function: Returns the EST hit pointing to (i.e., aligned to by Spidey) this
           exon (i.e., genomic region). At present, merely a synonym for
           $obj-&gt;feature2().
 Returns : An Bio::SeqFeatureI implementing object.
 Args    :
</pre> <h3>mismatches</h3>
<pre> Title   : mismatches
 Usage   : $obj-&gt;mismatches;
 Function: Returns the mismatches of the cDNA to (i.e., aligned to by Spidey) this
           exon (i.e., genomic region). 
 Returns : value of mismatches.
 Args    :
</pre> <h3>gaps</h3>
<pre> Title   : gaps
 Usage   : $obj-&gt;gaps;
 Function: Returns the gaps of the cDNA to (i.e., aligned to by Spidey) this
           exon (i.e., genomic region). 
 Returns : value of gaps.
 Args    :
</pre> <h3>donor</h3>
<pre> Title   : donor
 Usage   : $obj-&gt;donor;
 Function: Returns 0 if a splice donor site does not exist, or 
           1 if a splice donor site exists
 Returns : value of existence of donor splice site (0 or 1)
 Args    :
</pre> <h3>acceptor</h3>
<pre> Title   : acceptor
 Usage   : $obj-&gt;acceptor;
 Function: Returns 0 if a splice acceptor site does not exist, or 
           1 if a splice acceptor site exists
 Returns : value of existence of acceptor splice site (0 or 1)
 Args    :
</pre>
