---
title: "TFBS::Matrix::PFM(3)"
name: "tfbs-matrix-pfm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-matrix-pfm/"
description: "TFBS::Matrix::PFM – class for raw position frequency matrix patterns"
---

<p>TFBS::Matrix::PFM – class for raw position frequency matrix patterns</p> <h2>SYNOPSIS</h2>
<ul> <li>creating a TFBS::Matrix::PFM object manually:  <pre>    my $matrixref = [ [ 12,  3,  0,  0,  4,  0 ],
                      [  0,  0,  0, 11,  7,  0 ],
                      [  0,  9, 12,  0,  0,  0 ],
                      [  0,  0,  0,  1,  1, 12 ]
                    ];  
    my $pfm = TFBS::Matrix::PFM-&gt;new(-matrix =&gt; $matrixref,
                                     -name   =&gt; &quot;MyProfile&quot;,
                                     -ID     =&gt; &quot;M0001&quot;
                                    );
    # or
 
    my $matrixstring =
        &quot;12 3 0 0 4 0\n0 0 0 11 7 0\n0 9 12 0 0 0\n0 0 0 1 1 12&quot;;
 
    my $pfm = TFBS::Matrix::PFM-&gt;new(-matrixstring =&gt; $matrixstring,
                                     -name         =&gt; &quot;MyProfile&quot;,
                                     -ID           =&gt; &quot;M0001&quot;
                                    );
    </pre> </li> <li>retrieving a TFBS::Matix::PFM object from a database: <p>(See documentation of individual TFBS::DB::* modules to learn how to connect to different types of pattern databases and retrieve TFBS::Matrix::* objects from them.)</p>  <pre>    my $db_obj = TFBS::DB::JASPAR2-&gt;new
                    (-connect =&gt; [&quot;dbi:mysql:JASPAR2:myhost&quot;,
                                  &quot;myusername&quot;, &quot;mypassword&quot;]);
    my $pfm = $db_obj-&gt;get_Matrix_by_ID(&quot;M0001&quot;, &quot;PFM&quot;);
    # or
    my $pfm = $db_obj-&gt;get_Matrix_by_name(&quot;MyProfile&quot;, &quot;PFM&quot;);
    </pre> </li> <li>retrieving list of individual TFBS::Matrix::PFM objects from a TFBS::MatrixSet object <p>(See the TFBS::MatrixSet to learn how to create objects for storage and manipulation of multiple matrices.)</p>  <pre>    my @pfm_list = $matrixset-&gt;all_patterns(-sort_by=&gt;&quot;name&quot;);
    </pre> </li> <li>convert a raw frequency matrix to other matrix types:  <pre>    my $pwm = $pfm-&gt;to_PWM(); # convert to position weight matrix
    my $icm = $icm-&gt;to_ICM(); # convert to information con
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>TFBS::Matrix::PFM is a class whose instances are objects representing raw position frequency matrices (PFMs). A PFM is derived from N nucleotide patterns of fixed size, e.g. the set of sequences</p>

<pre>    AGGCCT
    AAGCCT
    AGGCAT
    AAGCCT
    AAGCCT
    AGGCAT
    AGGCCT
    AGGCAT
    AGGTTT
    AGGCAT
    AGGCCT
    AGGCCT
</pre>
<p>will give the matrix:</p>

<pre>    A:[ 12  3  0  0  4  0 ]
    C:[  0  0  0 11  7  0 ]
    G:[  0  9 12  0  0  0 ]
    T:[  0  0  0  1  1 12 ]
</pre>
<p>which contains the count of each nucleotide at each position in the sequence. (If you have a set of sequences as above and want to create a TFBS::Matrix::PFM object out of them, have a look at TFBS::PatternGen::SimplePFM module.)</p>
<p>PFMs are easily converted to other types of matrices, namely information content matrices and position weight matrices. A TFBS::Matrix::PFM object has the methods to_ICM and to_PWM which do just that, returning a TFBS::Matrix::ICM and TFBS::Matrix::PWM objects, respectively.</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $pfm = TFBS::Matrix::PFM-&gt;new(%args)
 Function: constructor for the TFBS::Matrix::PFM object
 Returns : a new TFBS::Matrix::PFM object
 Args    : # you must specify either one of the following three:
 
           -matrix,      # reference to an array of arrays of integers
              #or
           -matrixstring,# a string containing four lines
                         # of tab- or space-delimited integers
              #or
           -matrixfile,  # the name of a file containing four lines
                         # of tab- or space-delimited integers
           #######
 
           -name,        # string, OPTIONAL
           -ID,          # string, OPTIONAL
           -class,       # string, OPTIONAL
           -tags         # an array reference, OPTIONAL
Warnings  : Warns if the matrix provided has columns with different
            sums. Columns with different sums contradict the usual
            origin of matrix data and, unless you are absolutely sure
            that column sums _should_ be different, it would be wise to
            check your matrices.
</pre> <h3>column_sum</h3>
<pre> Title   : column_sum
 Usage   : my $nr_sequences = $pfm-&gt;column_sum()
 Function: calculates the sum of elements of one column
           (the first one by default) which normally equals the
           number of sequences used to derive the PFM. 
 Returns : the sum of elements of one column (an integer)
 Args    : columnn number (starting from 1), OPTIONAL - you DO NOT
           need to specify it unless you are dealing with a matrix
</pre> <h3>to_PWM</h3>
<pre> Title   : to_PWM
 Usage   : my $pwm = $pfm-&gt;to_PWM()
 Function: converts a raw frequency matrix (a TFBS::Matrix::PFM object)
           to position weight matrix. At present it assumes uniform
           background distribution of nucleotide frequencies.
 Returns : a new TFBS::Matrix::PWM object
 Args    : none; in the future releases, it should be able to accept
           a user defined background probability of the four
           nucleotides
</pre> <h3>to_ICM</h3>
<pre> Title   : to_ICM
 Usage   : my $icm = $pfm-&gt;to_ICM()
 Function: converts a raw frequency matrix (a TFBS::Matrix::PFM object)
           to information content matrix. At present it assumes uniform
           background distribution of nucleotide frequencies.
 Returns : a new TFBS::Matrix::ICM object
 Args    : -small_sample_correction # undef (default), 'schneider' or 'pseudocounts'
</pre>
<p>How a PFM is converted to ICM:</p>
<p>For a PFM element PFM[i,k], the probability without pseudocounts is estimated to be simply</p>

<pre>  p[i,k] = PFM[i,k] / Z
</pre>
<p>where - Z equals the column sum of the matrix i.e. the number of motifs used to construct the PFM. - i is the column index (position in the motif) - k is the row index (a letter in the alphacer, here k is one of (A,C,G,T)</p>
<p>Here is how one normally calculates the pseudocount-corrected positional probability p'[i,j]:</p>

<pre>  p'[i,k] = (PFM[i,k] + 0.25*sqrt(Z)) / (Z + sqrt(Z))
</pre>
<p>0.25 is for the flat distribution of nucleotides, and sqrt(Z) is the recommended pseudocount weight. In the general case,</p>

<pre>  p'[i,k] = (PFM[i,k] + q[k]*B) / (Z + B)
</pre>
<p>where q[k] is the background distribution of the letter (nucleotide) k, and B an arbitrary pseudocount value or expression (for no pseudocounts B=0).</p>
<p>For a given position i, the deviation from random distribution in bits is calculated as (Baldi and Brunak eq. 1.9 (2ed) or 1.8 (1ed)):</p>
<p>- for an arbitrary alphabet of A letters:</p>

<pre>  D[i] = log2(A) + sum_for_all_k(p[i,k]*log2(p[i,k]))
</pre>
<p>- special case for nucleotides (A=4)</p>

<pre>  D[i] = 2 + sum_for_all_k(p[i,k]*log2(p[i,k]))
</pre>
<p>D[i] equals the information content of the position i in the motif. To calculate the entire ICM, you have to calculate the contrubution of each nucleotide at a position i to D[i], i.e.</p>
<p>ICM[i,k] = p'[i,k] * D[i]</p> <h3>draw_logo</h3>
<pre> Title   : draw_logo
 Usage   : my $gd_image = $pfm-&gt;draw_logo()
 Function: draws a sequence logo; similar to the 
           method in TFBS::Matrix::ICM, but can automatically calculate
           error bars for drawing
 Returns : a GD image object (see documentation of GD module)
 Args    : many; PFM-specific options are:
           -small_sample_correction # One of 
                                    # &quot;Schneider&quot; (uses correction 
                                    #   described by Schneider et al.
                                    #   (Schneider t et al. (1986) J.Biol.Chem.
                                    # &quot;pseudocounts&quot; - standard pseudocount 
                                    #   correction,  more suitable for 
                                    #   PFMs with large r column sums
                                    # If the parameter is omitted, small
                                    # sample correction is not applied
           -draw_error_bars         # if true, adds error bars to each position
                                    # in the logo. To calculate the error bars,
                                    # it uses the -small_sample_connection
                                    # argument if explicitly set,  
                                    # or &quot;Schneider&quot; by default
For other args, see draw_logo entry in TFBS::Matrix::ICM documentation
</pre> <h3>add_PFM</h3>
<pre> Title   : add_PFM
 Usage   : $pfm-&gt;add_PFM($another_pfm)
 Function: adds the values of $pnother_pfm matrix to $pfm
 Returns : reference to the updated $pfm object
 Args    : a TFBS::Matrix::PFM object
</pre> <h3>name</h3> <h3>ID</h3> <h3>class</h3> <h3>matrix</h3> <h3>length</h3> <h3>revcom</h3> <h3>rawprint</h3> <h3>prettyprint</h3>
<p>The above methods are common to all matrix objects. Please consult TFBS::Matrix to find out how to use them.</p>
