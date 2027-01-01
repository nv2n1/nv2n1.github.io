---
title: "Bio::Align::ProteinStatistics(3)"
name: "bio-align-proteinstatistics"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-align-proteinstatistics/"
description: "Bio::Align::ProteinStatistics – Calculate Protein Alignment statistics (mostly distances)"
---

<p>Bio::Align::ProteinStatistics – Calculate Protein Alignment statistics (mostly distances)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Align::ProteinStatistics;
  use Bio::AlignIO;
  my $in = Bio::AlignIO-&gt;new(-format =&gt; 'fasta',
                            -file   =&gt; 'pep-104.fasaln');
  my $aln = $in-&gt;next_aln;
  my $pepstats = Bio::Align::ProteinStatistics-&gt;new();
  $kimura = $protstats-&gt;distance(-align =&gt; $aln,
                                 -method =&gt; 'Kimura');
  print $kimura-&gt;print_matrix;</code></pre><h2>DESCRIPTION</h2>
<p>This object is for generating various statistics from a protein alignment. Mostly it is where pairwise protein distances can be calculated.</p> <h2>REFERENCES</h2>
<p>D_Kimura - Kimura, M. 1983. The Neutral Theory of Molecular Evolution. CUP, <br/> Cambridge.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Align::ProteinStatistics-&gt;new();
 Function: Builds a new Bio::Align::ProteinStatistics object 
 Returns : an instance of Bio::Align::ProteinStatistics
 Args    :
</pre> <h3>distance</h3>
<pre> Title   : distance
 Usage   : my $distance_mat = $stats-&gt;distance(-align  =&gt; $aln, 
                                               -method =&gt; $method);
 Function: Calculates a distance matrix for all pairwise distances of
           sequences in an alignment.
 Returns : L&lt;Bio::Matrix::PhylipDist&gt; object
 Args    : -align  =&gt; Bio::Align::AlignI object
           -method =&gt; String specifying specific distance method 
                      (implementing class may assume a default)
</pre> <h3>available_distance_methods</h3>
<pre> Title   : available_distance_methods
 Usage   : my @methods = $stats-&gt;available_distance_methods();
 Function: Enumerates the possible distance methods
 Returns : Array of strings
 Args    : none
</pre> <h3>D - distance methods</h3> <h3>D_Kimura</h3>
<pre> Title   : D_Kimura
 Usage   : my $matrix = $pepstats-&gt;D_Kimura($aln);
 Function: Calculate Kimura protein distance (Kimura 1983) which 
           approximates PAM distance
           D = -ln ( 1 - p - 0.2 * p^2 )
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt;
</pre> <h3>Data Methods</h3> <h3>pairwise_stats</h3>
<pre> Title   : pairwise_stats
 Usage   : $obj-&gt;pairwise_stats($newval)
 Function: 
 Returns : value of pairwise_stats
 Args    : newvalue (optional)
</pre>
