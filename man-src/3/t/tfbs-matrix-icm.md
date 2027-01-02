---
title: "TFBS::Matrix::ICM(3)"
name: "tfbs-matrix-icm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-matrix-icm/"
description: "TFBS::Matrix::ICM – class for information content matrices of nucleotide patterns"
---

<p>TFBS::Matrix::ICM – class for information content matrices of nucleotide patterns</p> <h2>SYNOPSIS</h2>
<ul> <li>creating a TFBS::Matrix::ICM object manually:  <pre>    my $matrixref = [ [ 0.00, 0.30, 0.00, 0.00, 0.24, 0.00 ],
                      [ 0.00, 0.00, 0.00, 1.45, 0.42, 0.00 ],
                      [ 0.00, 0.89, 2.00, 0.00, 0.00, 0.00 ],
                      [ 0.00, 0.00, 0.00, 0.13, 0.06, 2.00 ]
                    ];  
    my $icm = TFBS::Matrix::ICM-&gt;new(-matrix =&gt; $matrixref,
                                     -name   =&gt; &quot;MyProfile&quot;,
                                     -ID     =&gt; &quot;M0001&quot;
                                    );
 
    # or
 
    my $matrixstring = &lt;&lt;ENDMATRIX
    2.00   0.30   0.00   0.00   0.24   0.00
    0.00   0.00   0.00   1.45   0.42   0.00
    0.00   0.89   2.00   0.00   0.00   0.00
    0.00   0.00   0.00   0.13   0.06   2.00
    ENDMATRIX
    ;
    my $icm = TFBS::Matrix::ICM-&gt;new(-matrixstring =&gt; $matrixstring,
                                     -name         =&gt; &quot;MyProfile&quot;,
                                     -ID           =&gt; &quot;M0001&quot;
                                    );
    </pre> </li> <li>retrieving a TFBS::Matix::ICM object from a database: <p>(See documentation of individual TFBS::DB::* modules to learn how to connect to different types of pattern databases and retrieve TFBS::Matrix::* objects from them.)</p>  <pre>    my $db_obj = TFBS::DB::JASPAR2-&gt;new
                    (-connect =&gt; [&quot;dbi:mysql:JASPAR2:myhost&quot;,
                                  &quot;myusername&quot;, &quot;mypassword&quot;]);
    my $pfm = $db_obj-&gt;get_Matrix_by_ID(&quot;M0001&quot;, &quot;ICM&quot;);
    # or
    my $pfm = $db_obj-&gt;get_Matrix_by_name(&quot;MyProfile&quot;, &quot;ICM&quot;);
    </pre> </li> <li>retrieving list of individual TFBS::Matrix::ICM objects from a TFBS::MatrixSet object <p>(see decumentation of TFBS::MatrixSet to learn how to create objects for storage and manipulation of multiple matrices)</p>  <pre>    my @icm_list = $matrixset-&gt;all_patterns(-sort_by=&gt;&quot;name&quot;);
    </pre> <p>* drawing a sequence logo</p>  <pre>    $icm-&gt;draw_logo(-file=&gt;&quot;logo.png&quot;, 
                    -full_scale =&gt;2.25,
                    -xsize=&gt;500,
                    -ysize =&gt;250, 
                    -graph_title=&gt;&quot;C/EBPalpha binding site logo&quot;, 
                    -x_title=&gt;&quot;position&quot;, 
                    -y_title=&gt;&quot;bits&quot;);
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>TFBS::Matrix::ICM is a class whose instances are objects representing position weight matrices (PFMs). An ICM is normally calculated from a raw position frequency matrix (see TFBS::Matrix::PFM for the explanation of position frequency matrices). For example, given the following position frequency matrix,</p>

<pre>    A:[ 12     3     0     0     4     0  ]
    C:[  0     0     0    11     7     0  ]
    G:[  0     9    12     0     0     0  ]
    T:[  0     0     0     1     1    12  ]
</pre>
<p>the standard computational procedure is applied to convert it into the following information content matrix:</p>

<pre>    A:[2.00  0.30  0.00  0.00  0.24  0.00]
    C:[0.00  0.00  0.00  1.45  0.42  0.00]
    G:[0.00  0.89  2.00  0.00  0.00  0.00]
    T:[0.00  0.00  0.00  0.13  0.06  2.00]
</pre>
<p>which contains the &quot;weights&quot; associated with the occurrence of each nucleotide at the given position in a pattern.</p>
<p>A TFBS::Matrix::PWM object is equipped with methods to search nucleotide sequences and pairwise alignments of nucleotide sequences with the pattern they represent, and return a set of sites in nucleotide sequence (a TFBS::SiteSet object for single sequence search, and a TFBS::SitePairSet for the alignment search).</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $icm = TFBS::Matrix::ICM-&gt;new(%args)
 Function: constructor for the TFBS::Matrix::ICM object
 Returns : a new TFBS::Matrix::ICM object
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
</pre> <h3>to_PWM</h3>
<pre> Title   : to_PWM
 Usage   : my $pwm = $icm-&gt;to_PWM()
 Function: converts an  information content matrix (a TFBS::Matrix::ICM object)
           to position weight matrix. At present it assumes uniform
           background distribution of nucleotide frequencies.
 Returns : a new TFBS::Matrix::PWM object
 Args    : none; in the future releases, it should be able to accept
           a user defined background probability of the four
           nucleotides
</pre> <h3>draw_logo</h3>
<pre> Title   : draw_logo
 Usage   : my $gdImageObj = $icm-&gt;draw_logo(%args)
 Function: Draws a &quot;sequence logo&quot;, a graphical representation
           of a possibly degenerate fixed-width nucleotide
           sequence pattern, from the information content matrix
 Returns : a GD::Image object;
           if you only need the image file you can ignore it
 Args    : -file,       # the name of the output PNG image file
                        # OPTIONAL: default none
           -xsize       # width of the image in pixels
                        # OPTIONAL: default 600
           -ysize       # height of the image in pixels
                        # OPTIONAL: default 5/8 of -x_size
           -startpos    # start position in the logo for x axis
                        # OPTIONAL: default is 1
           -margin      # size of image margins in pixels
                        # OPTIONAL: default 15% of -y_size
           -full_scale  # the maximum value on the y-axis, in bits
                        # OPTIONAL: default 2.25
           -graph_title,# the graph title
                        # OPTIONAL: default none
           -x_title,    # x-axis title; OPTIONAL: default none
           -y_title     # y-axis title; OPTIONAL: default none
           -error_bars  # reference to an array of S.D. values for each column; OPTIONAL
           -ps          # if true, produces a postscript string instead of a GD::Image object
            -pdf          # if true AND the -file argumant is used, produces an output pdf file
</pre> <h3>_draw_ps_logo</h3>
<pre> Title   : _draw_ps_logo 
 Usage   : my $postscript_string = $icm-&gt;_draw_ps_logo(%args)
           Internal method, should be accessed using draw_logo()
 Function: Draws a &quot;sequence logo&quot;, a graphical representation
           of a possibly degenerate fixed-width nucleotide
           sequence pattern, from the information content matrix
 Returns : a postscript string;
           if you only need the image file you can ignore it
 Args    : -file,       # the name of the output PNG image file
                        # OPTIONAL: default none
           -xsize       # width of the image in pixels
                        # OPTIONAL: default 600
           -ysize       # height of the image in pixels
                        # OPTIONAL: default 5/8 of -x_size
           -full_scale  # the maximum value on the y-axis, in bits
                        # OPTIONAL: default 2.25
           -graph_title,# the graph title
                        # OPTIONAL: default none
           -x_title,    # x-axis title; OPTIONAL: default none
           -y_title     # y-axis title; OPTIONAL: default none
</pre> <h3>_draw_svg_logo</h3> <h3>name</h3> <h3>ID</h3> <h3>class</h3> <h3>matrix</h3> <h3>length</h3> <h3>revcom</h3> <h3>rawprint</h3> <h3>prettyprint</h3>
<p>The above methods are common to all matrix objects. Please consult TFBS::Matrix to find out how to use them.</p>
