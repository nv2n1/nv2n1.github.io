---
title: "Bio::Matrix::PSM::SiteMatrixI(3)"
name: "bio-matrix-psm-sitematrixi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-matrix-psm-sitematrixi/"
description: "Bio::Matrix::PSM::SiteMatrixI – SiteMatrixI implementation, holds a position scoring matrix (or position weight matrix) and log-odds"
---

<p>Bio::Matrix::PSM::SiteMatrixI – SiteMatrixI implementation, holds a position scoring matrix (or position weight matrix) and log-odds</p> <h2>SYNOPSIS</h2>
<pre><code>  # You cannot use this module directly; see Bio::Matrix::PSM::SiteMatrix
  # for an example implementation</code></pre><h2>DESCRIPTION</h2>
<p>SiteMatrix is designed to provide some basic methods when working with position scoring (weight) matrices, such as transcription factor binding sites for example. A DNA PSM consists of four vectors with frequencies {A,C,G,T}. This is the minimum information you should provide to construct a PSM object. The vectors can be provided as strings with frequenciesx10 rounded to an int, going from {0..a} and 'a' represents the maximum (10). This is like MEME's compressed representation of a matrix and it is quite useful when working with relational DB. If arrays are provided as an input (references to arrays actually) they can be any number, real or integer (frequency or count).</p>
<p>When creating the object you can ask the constructor to make a simple pseudo count correction by adding a number (typically 1) to all positions (with the -correction option). After adding the number the frequencies will be calculated. Only use correction when you supply counts, not frequencies.</p>
<p>Throws an exception if: You mix as an input array and string (for example A matrix is given as array, C - as string). The position vector is (0,0,0,0). One of the probability vectors is shorter than the rest.</p>
<p>Summary of the methods I use most frequently (details below):</p>

<pre>  iupac - return IUPAC compliant consensus as a string
  score - Returns the score as a real number
  IC - information content. Returns a real number
  id - identifier. Returns a string
  accession - accession number. Returns a string
  next_pos - return the sequence probably for each letter, IUPAC
      symbol, IUPAC probability and simple sequence
  consenus letter for this position. Rewind at the end. Returns a hash.
  pos - current position get/set. Returns an integer.
  regexp - construct a regular expression based on IUPAC consensus.
      For example AGWV will be [Aa][Gg][AaTt][AaCcGg]
  width - site width
  get_string - gets the probability vector for a single base as a string.
  get_array - gets the probability vector for a single base as an array.
  get_logs_array - gets the log-odds vector for a single base as an array.
</pre>
<p>New methods, which might be of interest to anyone who wants to store PSM in a relational database without creating an entry for each position is the ability to compress the PSM vector into a string with losing usually less than 1% of the data. this can be done with:</p>

<pre>  my $str=$matrix-&gt;get_compressed_freq('A');
</pre>
<p>or</p>

<pre>  my $str=$matrix-&gt;get_compressed_logs('A');
</pre>
<p>Loading from a database should be done with new, but is not yest implemented. However you can still uncompress such string with:</p>

<pre>  my @arr=Bio::Matrix::PSM::_uncompress_string ($str,1,1); for PSM
</pre>
<p>or</p>

<pre>  my @arr=Bio::Matrix::PSM::_uncompress_string ($str,1000,2); for log odds
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email skirov@utk.edu</p> <h2>APPENDIX</h2> <h3>calc_weight</h3>
<pre> Title   : calc_weight
 Usage   : $self-&gt;calc_weight({A=&gt;0.2562,C=&gt;0.2438,G=&gt;0.2432,T=&gt;0.2568});
 Function: Recalculates the PSM (or weights) based on the PFM (the frequency matrix)
           and user supplied background model.
 Throws  : if no model is supplied
 Example :
 Returns :
 Args    : reference to a hash with background frequencies for A,C,G and T
</pre> <h3>next_pos</h3>
<pre> Title   : next_pos
 Usage   : my %base=$site-&gt;next_pos;
 Function: 
           Retrieves the next position features: frequencies and weights for
           A,C,G,T, the main letter (as in consensus) and the
           probabilty for this letter to occur at this position and
           the current position
 Throws  :
 Example :
 Returns : hash (pA,pC,pG,pT,lA,lC,lG,lT,base,prob,rel)
 Args    : none
</pre> <h3>curpos</h3>
<pre> Title   : curpos
 Usage   : my $pos=$site-&gt;curpos;
 Function: Gets/sets the current position. Converts to 0 if argument is minus and
            to width if greater than width
 Throws  :
 Example :
 Returns : integer
 Args    : integer
</pre> <h3>e_val</h3>
<pre> Title   : e_val
 Usage   : my $score=$site-&gt;e_val;
 Function: Gets/sets the e-value
 Throws  :
 Example :
 Returns : real number
 Args    : real number
</pre> <h3>consensus</h3>
<pre> Title   : consensus
 Usage   :
 Function: Returns the consensus
 Returns : string
 Args    : (optional) threshold value 1 to 10, default 5
           '5' means the returned characters had a 50% or higher presence at
           their position
</pre> <h3>accession_number</h3>
<pre> Title   : accession_number
 Usage   :
 Function: accession number, this will be unique id for the SiteMatrix object as
                        well for any other object, inheriting from SiteMatrix
 Throws  :
 Example :
 Returns : string
 Args    : string
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : my $width=$site-&gt;width;
 Function: Returns the length of the site
 Throws  :
 Example :
 Returns : number
 Args    :
</pre> <h3>IUPAC</h3>
<pre> Title   : IUPAC
 Usage   : my $iupac_consensus=$site-&gt;IUPAC;
 Function: Returns IUPAC compliant consensus
 Throws  :
 Example :
 Returns : string
 Args    :
</pre> <h3>IC</h3>
<pre> Title   : IC
 Usage   : my $ic=$site-&gt;IC;
 Function: Information content
 Throws  :
 Example :
 Returns : real number
 Args    : none
</pre> <h3>get_string</h3>
<pre> Title   : get_string
 Usage   : my $freq_A=$site-&gt;get_string('A');
 Function: Returns given probability vector as a string. Useful if you want to
           store things in a rel database, where arrays are not first choice
 Throws  : If the argument is outside {A,C,G,T}
 Example :
 Returns : string
 Args    : character {A,C,G,T}
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : my $id=$site-&gt;id;
 Function: Gets/sets the site id
 Throws  :
 Example :
 Returns : string
 Args    : string
</pre> <h3>regexp</h3>
<pre> Title   : regexp
 Usage   : my $regexp=$site-&gt;regexp;
 Function: Returns a regular expression which matches the IUPAC convention.
           N will match X, N, - and .
 Throws  :
 Example :
 Returns : string
 Args    :
</pre> <h3>regexp_array</h3>
<pre> Title   : regexp_array
 Usage   : my @regexp=$site-&gt;regexp;
 Function: Returns a regular expression which matches the IUPAC convention.
           N will match X, N, - and .
 Throws  :
 Example :
 Returns : array
 Args    :
 To do   : I have separated regexp and regexp_array, but
           maybe they can be rewritten as one - just check what
           should be returned
</pre> <h3>get_array</h3>
<pre> Title   : get_array
 Usage   : my @freq_A=$site-&gt;get_array('A');
 Function: Returns an array with frequencies for a specified base
 Throws  :
 Example :
 Returns : array
 Args    : char
</pre> <h3>_to_IUPAC</h3>
<pre> Title   : _to_IUPAC
 Usage   :
 Function: Converts a single position to IUPAC compliant symbol and
            returns its probability. For rules see the implementation.
 Throws  :
 Example :
 Returns : char, real number
 Args    : real numbers for A,C,G,T (positional)
</pre> <h3>_to_cons</h3>
<pre> Title   : _to_cons
 Usage   :
 Function: Converts a single position to simple consensus character and
            returns its probability. For rules see the implementation,
 Throws  :
 Example :
 Returns : char, real number
 Args    : real numbers for A,C,G,T (positional)
</pre> <h3>_calculate_consensus</h3>
<pre> Title   : _calculate_consensus
 Usage   :
 Function: Internal stuff
 Throws  :
 Example :
 Returns :
 Args    :
</pre> <h3>_compress_array</h3>
<pre> Title   : _compress_array
 Usage   :
 Function:  Will compress an array of real signed numbers to a string (ie vector of bytes)
                        -127 to +127 for bi-directional(signed) and 0..255 for unsigned ;
 Throws  :
 Example :  Internal stuff
 Returns :  String
 Args    :  array reference, followed by an max value and
                        direction (optional, default 1-unsigned),1 unsigned, any other is signed.
</pre> <h3>_uncompress_string</h3>
<pre> Title   : _uncompress_string
 Usage   :
 Function:  Will uncompress a string (vector of bytes) to create an array of real
            signed numbers (opposite to_compress_array)
 Throws  :
 Example :  Internal stuff
 Returns :  string, followed by an max value and
                        direction (optional, default 1-unsigned), 1 unsigned, any other is signed.
 Args    :  array
</pre> <h3>get_compressed_freq</h3>
<pre> Title   : get_compressed_freq
 Usage   :
 Function:  A method to provide a compressed frequency vector. It uses one byte to
                        code the frequence for one of the probability vectors for one position.
                        Useful for relational database. Improvement of the previous 0..a coding.
 Throws  :
 Example :  my $strA=$self-&gt;get_compressed_freq('A');
 Returns :  String
 Args    :  char
</pre> <h3>get_compressed_logs</h3>
<pre> Title   : get_compressed_logs
 Usage   :
 Function:  A method to provide a compressed log-odd vector. It uses one byte to
                        code the log value for one of the log-odds vectors for one position.
 Throws  :
 Example :  my $strA=$self-&gt;get_compressed_logs('A');
 Returns :  String
 Args    :  char
</pre> <h3>sequence_match_weight</h3>
<pre> Title   : sequence_match_weight
 Usage   :
 Function:  This method will calculate the score of a match, based on the PWM
            if such is associated with the matrix object. Returns undef if no
             PWM data is available.
 Throws  :   if the length of the sequence is different from the matrix width
 Example :  my $score=$matrix-&gt;sequence_match_weight('ACGGATAG');
 Returns :  Floating point
 Args    :  string
</pre> <h3>get_all_vectors</h3>
<pre> Title   : get_all_vectors
 Usage   :
 Function:  returns all possible sequence vectors to satisfy the PFM under
            a given threshold
 Throws  :  If threshold outside of 0..1 (no sense to do that)
 Example :  my @vectors=$self-&gt;get_all_vectors(4);
 Returns :  Array of strings
 Args    :  (optional) floating
</pre>
