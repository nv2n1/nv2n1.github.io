---
title: "Bio::Tools::Sim4::Exon(3)"
name: "bio-tools-sim4-exon"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-sim4-exon/"
description: "Bio::Tools::Sim4::Exon – A single exon determined by an alignment"
---

<p>Bio::Tools::Sim4::Exon – A single exon determined by an alignment</p> <h2>SYNOPSIS</h2>
<pre><code>  # See Bio::Tools::Sim4::Results for a description of the context.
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
<p>This class inherits from Bio::SeqFeature::SimilarityPair and represents an exon on a genomic sequence determined by similarity, that is, by aligning an EST sequence (using Sim4 in this case). Consequently, the notion of query and subject is always from the perspective of the genomic sequence: query refers to the genomic seq, subject to the aligned EST hit. Because of this, $exon-&gt;<b>start()</b>, $exon-&gt;<b>end()</b> etc will always return what you expect.</p>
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
</pre> <h2>AUTHOR - Ewan Birney, Hilmar Lapp</h2>
<p>Ewan Birney &lt;birney-at-sanger.ac.uk&gt; Hilmar Lapp &lt;hlapp-at-gmx.net&gt; or &lt;hilmar.lapp-at-pharma.novartis.com&gt;.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>percentage_id</h3>
<pre> Title   : percentage_id
 Usage   : $obj-&gt;percentage_id($newval)
 Function: This is a synonym for 100 * $obj-&gt;est_hit()-&gt;frac_identical().
 Returns : value of percentage_id
 Args    : newvalue (optional)
</pre> <h3>est_hit</h3>
<pre> Title   : est_hit
 Usage   : $est_feature = $obj-&gt;est_hit();
 Function: Returns the EST hit pointing to (i.e., aligned to by Sim4) this
           exon (i.e., genomic region). At present, merely a synonym for
           $obj-&gt;feature2().
 Returns : An Bio::SeqFeatureI implementing object.
 Args    :
</pre>
