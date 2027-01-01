---
title: "Bio::Tree::DistanceFactory(3)"
name: "bio-tree-distancefactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-distancefactory/"
description: "Bio::Tree::DistanceFactory – Construct a tree using distance based methods"
---

<p>Bio::Tree::DistanceFactory – Construct a tree using distance based methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tree::DistanceFactory;
  use Bio::AlignIO;
  use Bio::Align::DNAStatistics;
  my $tfactory = Bio::Tree::DistanceFactory-&gt;new(-method =&gt; "NJ");
  my $stats    = Bio::Align::DNAStatistics-&gt;new();
  my $alnin    = Bio::AlignIO-&gt;new(-format =&gt; 'clustalw',
                                   -file   =&gt; 'file.aln');
  my $aln = $alnin-&gt;next_aln;
  # Of course matrix can come from a different place
  # like PHYLIP if you prefer, Bio::Matrix::IO should be able
  # to parse many things
  my $jcmatrix = $stats-&gt;distance(-align =&gt; $aln,
                                  -method =&gt; 'Jukes-Cantor');
  my $tree = $tfactory-&gt;make_tree($jcmatrix);</code></pre><h2>DESCRIPTION</h2>
<p>This is a factory which will construct a phylogenetic tree based on the pairwise sequence distances for a set of sequences. Currently UPGMA (Sokal and Michener 1958) and NJ (Saitou and Nei 1987) tree construction methods are implemented.</p> <h2>REFERENCES</h2>
<p>Eddy SR, Durbin R, Krogh A, Mitchison G, (1998) &quot;Biological Sequence Analysis&quot;, Cambridge Univ Press, Cambridge, UK.</p>
<p>Howe K, Bateman A, Durbin R, (2002) &quot;QuickTree: building huge Neighbour-Joining trees of protein sequences.&quot; Bioinformatics 18(11):1546-1547.</p>
<p>Saitou N and Nei M, (1987) &quot;The neighbor-joining method: a new method for reconstructing phylogenetic trees.&quot; Mol Biol Evol 4(4):406-25.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason-at-bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tree::DistanceFactory-&gt;new();
 Function: Builds a new Bio::Tree::DistanceFactory object
 Returns : an instance of Bio::Tree::DistanceFactory
 Args    : -method =&gt; 'NJ' or 'UPGMA'
</pre> <h3>make_tree</h3>
<pre> Title   : make_tree
 Usage   : my $tree = $disttreefact-&gt;make_tree($matrix);
 Function: Build a Tree based on a distance matrix
 Returns : L&lt;Bio::Tree::TreeI&gt;
 Args    : L&lt;Bio::Matrix::MatrixI&gt; object
</pre> <h3>_nj</h3>
<pre> Title   : _nj
 Usage   : my $tree = $disttreefact-&gt;_nj($matrix);
 Function: Construct a tree based on distance matrix using the
           Neighbor Joining algorithm (Saitou and Nei, 1987)
           Implementation based on Kevin Howe's Quicktree implementation
           and uses his tricks (some based on Bill Bruno's work) to eliminate
           negative branch lengths
 Returns : L&lt;Bio::Tree::TreeI&gt;
 Args    : L&lt;Bio::Matrix::MatrixI&gt; object
</pre> <h3>_upgma</h3>
<pre> Title   : _upgma
 Usage   : my $tree = $disttreefact-&gt;_upgma($matrix);
 Function: Construct a tree based on alignment using UPGMA
 Returns : L&lt;Bio::Tree::TreeI&gt;
 Args    : L&lt;Bio::Matrix::MatrixI&gt; object
</pre> <h3>method</h3>
<pre> Title   : method
 Usage   : $obj-&gt;method($newval)
 Function:
 Example :
 Returns : value of method (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>check_additivity</h3>
<pre> Title     : check_additivity
 Usage     : if( $distance-&gt;check_additivity($matrix) ) {
             }
 Function  : See if matrix obeys additivity principal
 Returns   : boolean
 Args      : Bio::Matrix::MatrixI
 References: Based on a Java implementation by
             Peter Sestoft, sestoft@dina.kvl.dk 1999-12-07 version 0.3
             http://www.dina.kvl.dk/~sestoft/bsa.html
             which in turn is based on algorithms described in
             R. Durbin, S. Eddy, A. Krogh, G. Mitchison.
             Biological Sequence Analysis CUP 1998, Chapter 7.
</pre>
