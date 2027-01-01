---
title: "Bio::Tools::Profile(3)"
name: "bio-tools-profile"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-profile/"
description: "Bio::Tools::Profile – parse Profile output"
---

<p>Bio::Tools::Profile – parse Profile output</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::Tools::Profile;
 my $profile_parser = Bio::Tools::Profile-&gt;new(-fh =&gt;$filehandle );
 while( my $profile_feat = $profile_parser-&gt;next_result ) {
       push @profile_feat, $profile_feat;
}</code></pre><h2>DESCRIPTION</h2>
<pre> Parser for Profile output
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Tools::Profile-&gt;new();
 Function: Builds a new Bio::Tools::Profile object
 Returns : Bio::Tools::Profile
 Args    : -filename
           -fh ($filehandle)
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $feat = $profile_parser-&gt;next_result
 Function: Get the next result set from parser data
 Returns : L&lt;Bio::SeqFeature::FeaturePair&gt;
 Args    : none
</pre> <h3>create_feature</h3>
<pre> Title   : create_feature
 Usage   : my $feat= $profile_parser-&gt;create_feature($feature)
 Function: creates a Bio::SeqFeature::FeaturePair object
 Returns : L&lt;Bio::SeqFeature::FeaturePair&gt;
 Args    :
</pre>
