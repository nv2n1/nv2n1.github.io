---
title: "Bio::Tools::EMBOSS::Palindrome(3)"
name: "bio-tools-emboss-palindrome"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-emboss-palindrome/"
description: "Bio::Tools::EMBOSS::Palindrome – parse EMBOSS palindrome output"
---

<p>Bio::Tools::EMBOSS::Palindrome – parse EMBOSS palindrome output</p> <h2>SYNOPSIS</h2>
<pre><code>  # a simple script to turn palindrome output into GFF3
  use Bio::Tools::EMBOSS::Palindrome;
  use Bio::Tools::GFF;
  my $parser = Bio::Tools::EMBOSS::Palindrome-&gt;new(-file =&gt; $filename);
  my $out    = Bio::Tools::GFF-&gt;new(-gff_version =&gt; 3,
                                   -file =&gt; "&gt;$filename.gff");
  while( my $seq = $parser-&gt;next_seq ) {
     for my $feat ( $seq-&gt;get_SeqFeatures ) {
        $out-&gt;write_feature($feat);
     }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for the EMBOSS tool 'palindrome'. It will produce a Bio::Seq object for each sequence analyzed. The sequence will be empty (but will be of the correct length) and will have attached to it Bio::SeqFeature::FeaturePair objects which wil</p> <h3>FUTURE WORK</h3>
<p>It may be consolidated into another framework at a later time, but for the time being it will stay a separate modules.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via email or the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::EMBOSS::Palindrome-&gt;new();
 Function: Builds a new Bio::Tools::EMBOSS::Palindrome object 
 Returns : an instance of Bio::Tools::EMBOSS::Palindrome
 Args    : -file/-fh  =&gt; a filename or filehandle for
                         initializing the parser
</pre> <h3>next_seq</h3>
<pre> Title   : next_seq
 Usage   : my $seq = $parser-&gt;next_seq;
 Function: Get the next feature set from the 
 Returns : L&lt;Bio::SeqI&gt; object
 Args    : none
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : $obj-&gt;source_tag($newval)
 Function: Get/Set Source Tag ('palindrome') by default
 Returns : value of source_tag (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
