---
title: "Bio::Matrix::IO::mlagan(3)"
name: "bio-matrix-io-mlagan"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-io-mlagan/"
description: "Bio::Matrix::IO::mlagan – A parser for the mlagan substitution matrix"
---

<p>Bio::Matrix::IO::mlagan – A parser for the mlagan substitution matrix</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::IO;
  my $parser = Bio::Matrix::IO-&gt;new(-format =&gt; 'mlagan',
                                   -file   =&gt; 'nucmatrix.txt');
  my $matrix = $parser-&gt;next_matrix;
  my $gap_open = $parser-&gt;gap_open;
  my $gap_continue = $parser-&gt;gap_continue;</code></pre><h2>DESCRIPTION</h2>
<p>Use to read in and write out substitution matrix files suitable for use by mlagan.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::IO::mlagan-&gt;new();
 Function: Builds a new Bio::Matrix::IO::mlagan object 
 Returns : an instance of Bio::Matrix::IO::mlagan
 Args    :
</pre> <h3>next_matrix</h3>
<pre> Title   : next_matrix
 Usage   : my $matrix = $obj-&gt;next_matrix();
 Function: parses a matrix file
 Returns : L&lt;Bio::Matrix::Mlagan&gt;
 Args    : none
</pre> <h3>write_matrix</h3>
<pre> Title   : write_matrix
 Usage   : $obj-&gt;write_matrix($matrix)
 Function: Write out a matrix in mlagan format
 Returns : n/a
 Args    : L&lt;Bio::Matrix::Generic&gt;
</pre>
