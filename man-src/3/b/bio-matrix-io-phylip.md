---
title: "Bio::Matrix::IO::phylip(3)"
name: "bio-matrix-io-phylip"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-io-phylip/"
description: "Bio::Matrix::IO::phylip – A parser for PHYLIP distance matricies"
---

<p>Bio::Matrix::IO::phylip – A parser for PHYLIP distance matricies</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::IO;
  my $parser = Bio::Matrix::IO-&gt;new(-format   =&gt; 'phylip',
                                   -file     =&gt; 't/data/phylipdist.out');
  my $matrix = $parser-&gt;next_matrix;</code></pre><h2>DESCRIPTION</h2>
<p>This is a parser for PHYLIP distance matrix output.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::IO::phylip-&gt;new();
 Function: Builds a new Bio::Matrix::IO::phylip object 
 Returns : an instance of Bio::Matrix::IO::phylip
 Args    :
</pre> <h3>next_matrix</h3>
<pre> Title   : next_matrix
 Usage   : my $matrix = $parser-&gt;next_matrix
 Function: Get the next result set from parser data
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : none
</pre> <h3>write_matrix</h3>
<pre> Title   : write_matrix
 Usage   : $matio-&gt;write_matrix($matrix)
 Function: Write out a matrix in the phylip distance format
 Returns : none
 Args    : L&lt;Bio::Matrix::PhylipDist&gt;
</pre>
