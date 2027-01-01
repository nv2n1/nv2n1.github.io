---
title: "Bio::Tools::RepeatMasker(3)"
name: "bio-tools-repeatmasker"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-repeatmasker/"
description: "Bio::Tools::RepeatMasker – a parser for RepeatMasker output"
---

<p>Bio::Tools::RepeatMasker – a parser for RepeatMasker output</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tools::RepeatMasker;
    my $parser = Bio::Tools::RepeatMasker-&gt;new(-file =&gt; 'seq.fa.out');
    while( my $result = $parser-&gt;next_result ) {
      # get some value
    }</code></pre><h2>DESCRIPTION</h2>
<p>A parser for RepeatMasker output</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Shawn Hoon</h2>
<p>Email shawnh@fugu-sg.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tools::RepeatMasker-&gt;new();
 Function: Builds a new Bio::Tools::RepeatMasker object
 Returns : Bio::Tools::RepeatMasker
 Args    : -fh/-file =&gt; $val, for initing input, see Bio::Root::IO
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $r = $rpt_masker-&gt;next_result
 Function: Get the next result set from parser data
 Returns : Bio::SeqFeature::FeaturePair
           Feature1 is the Query coordinates and Feature2 is the Hit
 Args    : none
</pre>
