---
title: "Bio::Matrix::PSM::IO::transfac(3)"
name: "bio-matrix-psm-io-transfac"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-io-transfac/"
description: "Bio::Matrix::PSM::IO::transfac – PSM transfac parser"
---

<p>Bio::Matrix::PSM::IO::transfac – PSM transfac parser</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Matrix::PSM::IO for documentation</code></pre><h2>DESCRIPTION</h2>
<p>#</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
 Usage   : my $psmIO =  Bio::Matrix::PSM::IO-&gt;new(-format=&gt;'transfac', 
                                                 -file=&gt;$file);
 Function: Associates a file with the appropriate parser
 Throws  :
 Example :
 Args    :
 Returns : &quot;Bio::Matrix::PSM::$format&quot;-&gt;new(@args);
</pre> <h3>next_psm</h3>
<pre> Title   : next_psm
 Usage   : my $psm=$psmIO-&gt;next_psm();
 Function: Reads the next PSM from the input file, associated with this object
 Throws  : Upon finding a line, defining the matrix, where one or more positions
            are not defined, see _make_matrix
 Returns : Bio::Matrix::PSM::Psm object
 Args    : none
</pre> <h3>_parseMatrix</h3>
<pre> Title   : _parseMatrix
 Usage   :
 Function: Parses a line
 Throws  :
 Example :  Internal stuff
 Returns :  array (frequencies for A,C,G,T in this order).
 Args    :  string
</pre> <h3>_make_matrix</h3>
<pre> Title   : _make_matrix
 Usage   :
 Function:
 Throws  :  If a position is undefined, for example if you have line like this
            in the file you are parsing: 08  4,7,,9
 Example :  Internal stuff
 Returns :
 Args    :
</pre>
