---
title: "Bio::Tools::Hmmpfam(3)"
name: "bio-tools-hmmpfam"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-hmmpfam/"
description: "Bio::Tools::Hmmpfam – Parser for Hmmpfam program"
---

<p>Bio::Tools::Hmmpfam – Parser for Hmmpfam program</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Hmmpfam;
  my @hmmpfam_feat;
  my $hmmpfam_parser = Bio::Tools::Hmmpfam-&gt;new(-fh =&gt;$filehandle );
  while( my $hmmpfam_feat = $hmmpfam_parser-&gt;next_result ) {
        push @hmmpfam_feat, $hmmpfam_feat;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Parser for Hmmpfam program. See also Bio::SearchIO::hmmer.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<pre> User feedback is an integral part of the evolution of this and other
 Bioperl modules. Send your comments and suggestions preferably to
 the Bioperl mailing list.  Your participation is much appreciated.
  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Balamurugan Kumarasamy</h2>
<pre> Email: fugui@worf.fugu-sg.org
</pre> <h2>APPENDIX</h2>
<pre> The rest of the documentation details each of the object methods.
 Internal methods are usually preceded with a _
</pre> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::Hmmpfam-&gt;new(-fh=&gt;$filehandle);
 Function: Builds a new Bio::Tools::Hmmpfam object
 Returns : Bio::Tools::Hmmpfam
 Args    : -filename
           -fh (filehandle)
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $feat = $hmmpfam_parser-&gt;next_result
 Function: Get the next result set from parser data
 Returns : L&lt;Bio::SeqFeature::Generic&gt;
 Args    : none
</pre> <h3>create_feature</h3>
<pre> Title   : create_feature
 Usage   : my $feat=$hmmpfam_parser-&gt;create_feature($feature,$seqname)
 Function: creates a SeqFeature Generic object
 Returns : L&lt;Bio::SeqFeature::Generic&gt;
 Args    :
</pre> <h3>seqname</h3>
<pre> Title   :   seqname
 Usage   :   obj-&gt;seqname($seqname)
 Function:   Internal(not to be used directly)
 Returns :
 Args    :   seqname
</pre>
