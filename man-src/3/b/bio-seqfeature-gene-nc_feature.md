---
title: "Bio::SeqFeature::Gene::NC_Feature(3)"
name: "bio-seqfeature-gene-nc_feature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-nc_feature/"
description: "Bio::SeqFeature::Gene::NC_Feature.pm – superclass for non-coding features"
---

<p>Bio::SeqFeature::Gene::NC_Feature.pm – superclass for non-coding features</p> <h2>SYNOPSIS</h2>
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
<p>Email dblock@gnf.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>is_coding</h3>
<pre> Title   : is_coding
 Usage   : if ($feature-&gt;is_coding()) {
                     #do something
            }
 Function: Whether or not the feature codes for amino acid.
 Returns : FALSE
 Args    : none
</pre> <h3>cds</h3>
<pre> Title   : cds
 Usage   : $cds=$feature-&gt;cds();
 Function: get the coding sequence of this feature
 Returns : undef
 Args    : none
</pre>
