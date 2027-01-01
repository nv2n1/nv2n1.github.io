---
title: "Bio::SeqFeature::Gene::UTR(3)"
name: "bio-seqfeature-gene-utr"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-gene-utr/"
description: "Bio::SeqFeature::Gene::UTR – A feature representing an untranslated region that is part of a transcriptional unit"
---

<p>Bio::SeqFeature::Gene::UTR – A feature representing an untranslated region <br/> that is part of a transcriptional unit</p> <h2>SYNOPSIS</h2>
<pre><code>See documentation of methods</code></pre><h2>DESCRIPTION</h2>
<p>A UTR is a Bio::SeqFeature::Gene::ExonI compliant object that is non-coding, and can be either 5' or 3' in a transcript.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email dblock@gene.pbi.nrc.ca</p> <h2>CONTRIBUTORS</h2>
<p>This is based on the Gene Structure scaffolding erected by Hilmar Lapp (hlapp@gmx.net).</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   :
 Function: We override the constructor here to set is_coding to false
           unless explicitly overridden.
 Example :
 Returns : 
 Args    :
</pre> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : $tag = $feat-&gt;primary_tag()
 Function: Returns the primary tag for a feature,
           eg 'utr5prime'.  This method insures that 5prime/3prime information
           is uniformly stored
 Returns : a string 
 Args    : none
</pre>
