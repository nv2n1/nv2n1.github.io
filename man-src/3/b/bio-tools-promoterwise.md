---
title: "Bio::Tools::Promoterwise(3)"
name: "bio-tools-promoterwise"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-promoterwise/"
description: "Bio::Tools::Promoterwise – parser for Promoterwise tab format output"
---

<p>Bio::Tools::Promoterwise – parser for Promoterwise tab format output</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tools::Promoterwise;
  my $pw = Bio::Tools::Promoterwise-&gt;new(-file=&gt;"out",
                                         -query1_seq=&gt;$seq1,
                                         -query2_seq=&gt;$seq2);
  while (my $fp = $pw-&gt;next_result){
    print "Hit Length: ".$fp-&gt;feature1-&gt;length."\n";
    print "Hit Start: ".$fp-&gt;feature1-&gt;start."\n";
    print "Hit End: ".$fp-&gt;feature1-&gt;end."\n";
    print "Hsps: \n";
    my @first_hsp = $fp-&gt;feature1-&gt;sub_SeqFeature;
    my @second_hsp = $fp-&gt;feature2-&gt;sub_SeqFeature;
    foreach my $i (0..$#first_hsp){
      print $first_hsp[$i]-&gt;start. " ".$first_hsp[$i]-&gt;end." ".
            $second_hsp[$i]-&gt;start. " ".$second_hsp[$i]-&gt;end."\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>Promoteriwise is an alignment algorithm that relaxes the constraint that local alignments have to be co-linear. Otherwise it provides a similar model to DBA, which is designed for promoter sequence alignments. Promoterwise is written by Ewan Birney. It is part of the wise2 package available at &lt;ftp://ftp.ebi.ac.uk/pub/software/unix/wise2/&gt;</p>
<p>This module is the parser for the Promoterwise output in tab format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $obj = Bio::Tools::Promoterwise-&gt;new();
 Function: Builds a new Bio::Tools::Promoterwise object
 Returns : L&lt;Bio::Tools::Promoterwise&gt;
 Args    : -fh/-file =&gt; $val, # for initing input, see Bio::Root::IO
</pre> <h3>next_result</h3>
<pre> Title   : next_result
 Usage   : my $r = $rpt_masker-&gt;next_result
 Function: Get the next result set from parser data
 Returns : an  L&lt;Bio::SeqFeature::FeaturePair&gt;
 Args    : none
</pre>
