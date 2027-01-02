---
title: "Bio::FeatureIO::bed(3)"
name: "bio-featureio-bed"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio-bed/"
description: "Bio::FeatureIO::bed – read/write features from UCSC BED format"
---

<p>Bio::FeatureIO::bed – read/write features from UCSC BED format</p> <h2>SYNOPSIS</h2>
<pre><code>  my $in = Bio::FeatureIO(-format =&gt; 'bed', -file =&gt; 'file.bed');
  for my $feat ($in-&gt;next_feature) {
    # do something with $feat (a Bio::SeqFeature::Annotated object)
  }
  my $out = Bio::FeatureIO(-format=&gt;'bed');
  for my $feat ($seq-&gt;get_seqFeatures) {
    $out-&gt;write_feature($feat);
  }</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;http://www.genome.ucsc.edu/goldenPath/help/customTrack.html#BED&gt;.</p>
<p>Currently for read and write only the first 6 fields (chr, start, end, name, score, strand) are supported.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Allen Day</h2>
<p>Email allenday@ucla.edu</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_initialize</h3>
<pre> Title   : _initialize
 Function: initializes BED for reading/writing
 Args    : all optional:
           name          description
           ----------------------------------------------------------
           -name         the name for the BED track, stored in header
                         name defaults to localtime()
           -description  the description for the BED track, stored in
                         header.  defaults to localtime().
           -use_score    whether or not the score attribute of
                         features should be used when rendering them.
                         the higher the score the darker the color.
                         defaults to 0 (false)
</pre> <h3>use_score</h3>
<pre> Title   : use_score
 Usage   : $obj-&gt;use_score($newval)
 Function: should score be used to adjust feature color when rendering?  set to true if so.
 Example : 
 Returns : value of use_score (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $obj-&gt;name($newval)
 Function: name of BED track
 Example : 
 Returns : value of name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description($newval)
 Function: description of BED track
 Example : 
 Returns : value of description (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
