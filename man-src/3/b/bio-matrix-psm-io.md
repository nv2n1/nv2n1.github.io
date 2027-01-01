---
title: "Bio::Matrix::PSM::IO(3)"
name: "bio-matrix-psm-io"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io/"
description: "Bio::Matrix::PSM::IO – PSM parser"
---

<p>Bio::Matrix::PSM::IO – PSM parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Matrix::PSM::IO;
  my $psmIO= Bio::Matrix::PSM::IO-&gt;new(-file=&gt;$file, -format=&gt;'transfac');
  my $release=$psmIO-&gt;release; #Using Bio::Matrix::PSM::PsmHeader methods
  my $release=$psmIO-&gt;release;
  while (my $psm=$psmIO-&gt;next_psm) {
   my %psm_header=$psm-&gt;header;
   my $ic=$psm_header{IC};
   my $sites=$psm_header{sites};
   my $width=$psm_header{width};
   my $score=$psm_header{e_val};
   my $IUPAC=$psm-&gt;IUPAC;
  }
  my $instances=$psm-&gt;instances;
  foreach my $instance (@{$instances}) {
    my $id=$instance-&gt;primary_id;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to read DNA position scoring matrices and/or their respective sequence matches from a file.</p>
<p>There are two header methods, one belonging to Bio::Matrix::PSM::IO::driver and the other to Bio::Matrix::PSM::Psm. They provide general information about the file (driver) and for the current PSM result (Psm) respectively. Psm header method always returns the same thing, but some values in the hash might be empty, depending on the file you are parsing. You will get undef in this case (no exceptions are thrown).</p>
<p>Please note that the file header data (commenatries, version, input data, configuration, etc.) might be obtained through Bio::Matrix::PSM::PsmHeader methods. Some methods are driver specific (meme, transfac, etc.): meme: weight mast: seq, instances</p>
<p>If called when you parse a different file type you will get undef. For example:</p>

<pre>  my $psmIO= Bio::Matrix::PSM::IO-&gt;new(file=&gt;$file, format=&gt;'transfac');
  my %seq=$psmIO-&gt;seq;
</pre>
<p>will return an empty hash. To see all methods and how to use them go to Bio::Matrix::PSM::PsmHeaderI.</p>
<p>See also Bio::Matrix::PSM::PsmI for details on using and manipulating the parsed data.</p>
<p>The only way to write PFM/PWM is through masta module (something like fasta for DNA matrices). You can see an example by reading Bio::Matrix::PSM::IO::masta documentation.</p> <h2>See also</h2>
<p>Bio::Matrix::PSM::PsmI, Bio::Matrix::PSM::PsmHeaderI, Bio::Matrix::PSM::IO::masta</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Stefan Kirov</h2>
<p>Email skirov@utk.edu</p> <h2>APPENDIX</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'meme', 
                                                 -file=&gt;$file);
 Function: Associates a file with the appropriate parser
 Throws  : Throws if the file passed is in HTML format or 
           if some criteria for the file
           format are not met. See L&lt;Bio::Matrix::PSM::IO::meme&gt; and 
           L&lt;Bio::Matrix::PSM::IO::transfac&gt; for more details.
 Example :
 Returns : psm object, associated with a file with matrix file
 Args    : hash
</pre> <h3>fh</h3>
<pre> Title   : fh
 Usage   : $obj-&gt;fh
 Function: Get a filehandle type access to the matrix parser
 Example : $fh = $obj-&gt;fh;      # make a tied filehandle
           $matrix = &lt;$fh&gt;;     # read a matrix object
 Returns : filehandle tied to Bio::Matrix::PSM::IO class
 Args    : none
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL Matrix::PSM::IO stuff*
 Function: Loads up (like use) a module at run time on demand
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Returns : guessed format of filename (lower case)
 Args    : filename
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $psm=$psmIO-&gt;next_psm();
 Function: Reads the next PSM from the input file, associated with this object
 Throws  : Throws if there ara format violations in the input file (checking is not
            very strict with all drivers).
 Example :
 Returns : Bio::Matrix::PSM::Psm object
 Args    : none
</pre> <h3>_parseMatrix</h3>
<pre> Title   : _parseMatrix
 Usage   :
 Function: Parses the next site matrix information in the meme file
 Throws  :
 Example :  Internal stuff
 Returns :  hash as for constructing a SiteMatrix object (see SiteMatrixI)
 Args    :  string
</pre> <h3>_parseInstance</h3>
<pre> Title   : _parseInstance
 Usage   :
 Function: Parses the next sites instances from the meme file
 Throws  :
 Example : Internal stuff
 Returns : Bio::Matrix::PSM::SiteMatrix object
 Args    : array references
</pre> <h3>_parse_coordinates</h3>
<pre> Title   : _parse_coordinates
 Usage   :
 Function:
 Throws  :
 Example : Internal stuff
 Returns :
 Args    :
</pre> <h3>header</h3>
<pre> Title   : header
 Usage   :  my %header=$psmIO-&gt;header;
 Function:  Returns the header for the PSM file, format specific
 Throws  :
 Example :
 Returns :  Hash or a single string with driver specific information
 Args    :  none
</pre> <h3>_make_matrix</h3>
<pre> Title   : _make_matrix
 Usage   :
 Function: makes a matrix from 4 array references (A C G T)
 Throws  :
 Example :
 Returns : SiteMatrix object
 Args    : array of references(A C G T)
</pre>
