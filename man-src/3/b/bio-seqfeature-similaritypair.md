---
title: "Bio::SeqFeature::SimilarityPair(3)"
name: "bio-seqfeature-similaritypair"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-similaritypair/"
description: "Bio::SeqFeature::SimilarityPair – Sequence feature based on the similarity of two sequences."
---

<p>Bio::SeqFeature::SimilarityPair – Sequence feature based on the similarity <br/> of two sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>  $sim_pair = Bio::SeqFeature::SimilarityPair-&gt;from_searchResult($blastHit);
  $sim = $sim_pair-&gt;query(); # a Bio::SeqFeature::Similarity object - the query
  $sim = $sim_pair-&gt;hit();   # dto - the hit.
  # some properties for the similarity pair
  $expect = $sim_pair-&gt;significance();
  $score = $sim_pair-&gt;score();
  $bitscore = $sim_pair-&gt;bits();
  # this will not write the description for the sequence (only its name)
  print $sim_pair-&gt;query()-&gt;gff_string(), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>Lightweight similarity search result as a pair of Similarity features. This class inherits off Bio::SeqFeature::FeaturePair and therefore implements Bio::SeqFeatureI, whereas the two features of the pair are descendants of Bio::SeqFeature::Generic, with better support for representing similarity search results in a cleaner way.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email hlapp@gmx.net or hilmar.lapp@pharma.novartis.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $similarityPair = Bio::SeqFeature::SimilarityPair-&gt;new
                                 (-hit   =&gt; $hit,
                                  -query =&gt; $query,
                                  -source =&gt; 'blastp');
 Function: Initializes a new SimilarityPair object
 Returns : Bio::SeqFeature::SimilarityPair
 Args    : -query =&gt; The query in a Feature pair 
           -hit   =&gt; (formerly '-subject') the subject/hit in a Feature pair
</pre> <h3>query</h3>
<pre> Title   : query
 Usage   : $query_feature = $obj-&gt;query();
           $obj-&gt;query($query_feature);
 Function: The query object for this similarity pair
 Returns : Bio::SeqFeature::Similarity
 Args    : [optional] Bio::SeqFeature::Similarity
</pre>
<p>See Bio::SeqFeature::Similarity, Bio::SeqFeature::FeaturePair</p> <h3>subject</h3>
<pre> Title   : subject
 Usage   : $sbjct_feature = $obj-&gt;subject();
           $obj-&gt;subject($sbjct_feature);
 Function: Get/Set Subject for a SimilarityPair 
 Returns : Bio::SeqFeature::Similarity
 Args    : [optional] Bio::SeqFeature::Similarity
</pre> <h3>hit</h3>
<pre> Title   : hit
 Usage   : $sbjct_feature = $obj-&gt;hit();
           $obj-&gt;hit($sbjct_feature);
 Function: Get/Set Hit for a SimilarityPair 
 Returns : Bio::SeqFeature::Similarity
 Args    : [optional] Bio::SeqFeature::Similarity
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : $source = $obj-&gt;source_tag(); # i.e., program
           $obj-&gt;source_tag($evalue);
 Function: Gets the source tag (program name typically) for a feature 
 Returns : string
 Args    : [optional] string
</pre> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $evalue = $obj-&gt;significance();
           $obj-&gt;significance($evalue);
 Function: 
 Returns : 
 Args    :
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $score = $obj-&gt;score();
           $obj-&gt;score($value);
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
</pre>
