---
title: "Bio::Matrix::IO(3)"
name: "bio-matrix-io"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-io/"
description: "Bio::Matrix::IO – A factory for Matrix parsing"
---

<p>Bio::Matrix::IO – A factory for Matrix parsing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::IO;
  my $parser = Bio::Matrix::IO-&gt;new(-format =&gt; 'scoring',
                                    -file   =&gt; 'BLOSUMN50');
  my $matrix = $parser-&gt;next_matrix;</code></pre><h2>DESCRIPTION</h2>
<p>This is a general factory framework for writing parsers for Matricies. This includes parsing output from distance output like PHYLIP's ProtDist. Additionally it should be possible to fit parsers for PWM and PSSMs once their Matrix objects are written.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Matrix::IO-&gt;new();
 Function: Builds a new Bio::Matrix::IO object 
 Returns : an instance of Bio::Matrix::IO
 Args    :
</pre> <h3>newFh</h3>
<pre> Title   : newFh
 Usage   : $fh = Bio::Matrix::IO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
 Function: does a new() followed by an fh()
 Example : $fh = Bio::Matrix::IO-&gt;newFh(-file=&gt;$filename,-format=&gt;'Format')
           $matrix = &lt;$fh&gt;;   # read a matrix object
           print $fh $matrix; # write a matrix object
 Returns : filehandle tied to the Bio::SeqIO::Fh class
 Args    :
</pre> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function: Get a filehandle type access to the matrix parser
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $matrix = &lt;$fh&gt;;     # read a matrix object
           print $fh $matrix;   # write a matrix object
 Returns : filehandle tied to Bio::Matrix::IO class
 Args    : none
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $obj-&gt;format()
 Function: Get the matrix format
 Returns : matrix format
 Args    : none
</pre> <h3>next_matrix</h3>
<pre> Title   : next_matrix
 Usage   : my $matrix = $matixio-&gt;next_matrix;
 Function: Parse the next matrix from the data stream
 Returns : L&lt;Bio::Matrix::MatrixI&gt; type object or undef when finished
 Args    : none
</pre> <h3>write_matrix</h3>
<pre> Title   : write_matrix
 Usage   : $io-&gt;write_matrix($matrix)
 Function: Writes a matrix out to the data stream
 Returns : none
 Args    : Array of Bio::Matrix::MatrixI object
          - note that not all matricies can be converted to 
            each format, beware with mixing matrix types and output formats
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL Matrix::IO stuff*
 Function: Loads up (like use) a module at run time on demand
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Returns : guessed format of filename (lower case)
 Args    : filename
</pre>
