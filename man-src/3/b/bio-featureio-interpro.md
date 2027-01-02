---
title: "Bio::FeatureIO::interpro(3)"
name: "bio-featureio-interpro"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-featureio-interpro/"
description: "Bio::FeatureIO::interpro – read features from InterPro XML"
---

<p>Bio::FeatureIO::interpro – read features from InterPro XML</p> <h2>SYNOPSIS</h2>
<pre><code>  my $in = Bio::FeatureIO(-format=&gt;'interpro');
  while (my $feat = $in-&gt;next_feature) {
    # do something with the Bio::SeqFeatureI object
  }</code></pre><h2>DESCRIPTION</h2>
<p>See &lt;http://www.ebi.ac.uk/interpro/documentation.html&gt;.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email allenday@ucla.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3><b>_push_feature_buffer()</b></h3>
<pre> Usage   :
 Function:
 Returns : 
 Args    :
</pre> <h3><b>_shift_feature_buffer()</b></h3>
<pre> Usage   :
 Function:
 Returns : 
 Args    :
</pre> <h3><b>xml_parser()</b></h3>
<pre> Usage   : $obj-&gt;xml_parser($newval)
 Function: 
 Example : 
 Returns : value of xml_parser (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
