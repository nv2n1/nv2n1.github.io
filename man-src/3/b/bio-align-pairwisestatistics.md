---
title: "Bio::Align::PairwiseStatistics(3)"
name: "bio-align-pairwisestatistics"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-align-pairwisestatistics/"
description: "Bio::Align::PairwiseStatistics – Base statistic object for Pairwise Alignments"
---

<p>Bio::Align::PairwiseStatistics – Base statistic object for Pairwise Alignments</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  my $stats = Bio::Align::PairwiseStatistics-&gt;new();
  # get alignment object of two sequences somehow
  my $pwaln;
  print $stats-&gt;number_of_comparable_bases($pwaln);
  my $score = $stats-&gt;score_nuc($pwaln);</code></pre><h2>DESCRIPTION</h2>
<p>Calculate pairwise statistics.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>number_of_comparable_bases</h3>
<pre> Title   : number_of_comparable_bases
 Usage   : my $bases = $stat-&gt;number_of_comparable_bases($aln);
 Function: Returns the count of the number of bases that can be
           compared (L) in this alignment ( length - gaps)
 Returns : integer
 Args    : L&lt;Bio::Align::AlignI&gt;
</pre> <h3>number_of_differences</h3>
<pre> Title   : number_of_differences
 Usage   : my $nd = $stat-&gt;number_of_distances($aln);
 Function: Returns the number of differences between two sequences
 Returns : integer
 Args    : L&lt;Bio::Align::AlignI&gt;
</pre> <h3>number_of_gaps</h3>
<pre> Title   : number_of_gaps
 Usage   : my $nd = $stat-&gt;number_of_gaps($aln);
 Function: Returns the number of gapped positions among sequences in alignment
 Returns : integer
 Args    : L&lt;Bio::Align::AlignI&gt;
</pre> <h3>score_nuc</h3>
<pre> Title   : score_nuc
 Usage   : my $score = $stat-&gt;score_nuc($aln);
             or
           my $score = $stat-&gt;score_nuc(
             -aln =&gt;$aln,
             -match    =&gt; 1,
             -mismatch =&gt; -1,
             -gap_open =&gt; -1,
             -gap_ext  =&gt; -1
           );
 Function: Calculate the score of an alignment of 2 nucleic acid sequences. The
           scoring parameters can be specified. Otherwise the blastn default
           parameters are used: match = 2, mismatch = -3, gap opening = -5, gap
           extension = -2
 Returns : alignment score (number)
 Args    : L&lt;Bio::Align::AlignI&gt;
           match score [optional]
           mismatch score [optional]
           gap opening score [optional]
           gap extension score [optional]
</pre>
