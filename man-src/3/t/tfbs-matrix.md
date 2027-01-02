---
title: "TFBS::Matrix(3)"
name: "tfbs-matrix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-matrix/"
description: "TFBS::Matrix – base class for matrix patterns, containing methods common to all"
---

<p>TFBS::Matrix – base class for matrix patterns, containing methods common to all</p> <h2>DESCRIPTION</h2>
<p>TFBS::Matrix is a base class consisting of universal constructor called by its subclasses (TFBS::Matrix::*), and matrix manipulation methods that are independent of the matrix type. It is not meant to be instantiated itself.</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt; Modified by Eivind Valen eivind.valen@gmail.com</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>matrix</h3>
<pre> Title   : matrix
 Usage   : my $matrix = $pwm-&gt;matrix();
           $pwm-&gt;matrix( [ [12, 3, 0, 0, 4, 0],
                           [ 0, 0, 0,11, 7, 0],
                           [ 0, 9,12, 0, 0, 0],
                           [ 0, 0, 0, 1, 1,12]
                         ]);
 Function: get/set for the matrix data
 Returns : a reference to 2D array of integers(PFM) or floats (ICM, PWM)
 Args    : none for get;
           a four line string, reference to 2D array, or a 2D piddle for set
</pre> <h3>pdl_matrix</h3>
<pre> Title   : pdl_matrix
 Usage   : my $pdl = $pwm-&gt;pdl_matrix();
 Function: access the PDL matrix used to store the actual
           matrix data directly
 Returns : a PDL object, aka a piddle
 Args    : none
</pre> <h3>revcom</h3>
<pre> Title   : revcom
 Usage   : my $revcom_pfm = $pfm-&gt;revcom();
 Function: create a matrix pattern object which is reverse complement
            of the current one
 Returns : a TFBS::Matrix::* object of the same type as the one
            the method acted upon
 Args    : none
</pre> <h3>rawprint</h3>
<pre> Title   : rawprint
 Usage   : my $rawstring = $pfm-&gt;rawprint);
 Function: convert matrix data to a simple tab-separated format
 Returns : a four-line string of tab-separated integers or floats
 Args    : none
</pre> <h3>prettyprint</h3>
<pre> Title   : prettyprint
 Usage   : my $prettystring = $pfm-&gt;prettyprint();
 Function: convert matrix data to a human-readable string format
 Returns : a four-line string with nucleotides and aligned numbers
 Args    : none
</pre> <h3>STAMPprint</h3>
<pre> Title   : STAMPprint
 Usage   : my $STAMPstring = $pfm-&gt;STAMPprint();
 Function: Convert the matrix to STAMP readable format
 Returns : A string of the matrix in a TRANSFAC like format for STAMP
 Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $pattern_length = $pfm-&gt;length;
 Function: gets the pattern length in nucleotides
            (i.e. number of columns in the matrix)
 Returns : an integer
 Args    : none
</pre> <h3>randomize_columns</h3>
<pre> Title   : randomize_columns
 Usage   : $pfm-&gt;randomize_columns();
 Function: Randomizes the columns of a matrix (in place).
 Returns : Nothing
 Args    : none
</pre>
