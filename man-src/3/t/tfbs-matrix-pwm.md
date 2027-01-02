---
title: "TFBS::Matrix::PWM(3)"
name: "tfbs-matrix-pwm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-matrix-pwm/"
description: "TFBS::Matrix::PWM – class for position weight matrices of nucleotide patterns"
---

<p>TFBS::Matrix::PWM – class for position weight matrices of nucleotide patterns</p> <h2>SYNOPSIS</h2>
<ul> <li>creating a TFBS::Matrix::PWM object manually:  <pre>    my $matrixref = [ [ 0.61, -3.16,  1.83, -3.16,  1.21, -0.06],
                      [-0.15, -2.57, -3.16, -3.16, -2.57, -1.83],
                      [-1.57,  1.85, -2.57, -1.34, -1.57,  1.14],
                      [ 0.31, -3.16, -2.57,  1.76,  0.24, -0.83]
                    ];
    my $pwm = TFBS::Matrix::PWM-&gt;new(-matrix =&gt; $matrixref,
                                     -name   =&gt; &quot;MyProfile&quot;,
                                     -ID     =&gt; &quot;M0001&quot;
                                    );
    # or
    my $matrixstring = &lt;&lt;ENDMATRIX
     0.61 -3.16  1.83 -3.16  1.21 -0.06
    -0.15 -2.57 -3.16 -3.16 -2.57 -1.83
    -1.57  1.85 -2.57 -1.34 -1.57  1.14
     0.31 -3.16 -2.57  1.76  0.24 -0.83
    ENDMATRIX
    ;
    my $pwm = TFBS::Matrix::PWM-&gt;new(-matrixstring =&gt; $matrixstring,
                                     -name         =&gt; &quot;MyProfile&quot;,
                                     -ID           =&gt; &quot;M0001&quot;
                                    );
    </pre> </li> <li>retrieving a TFBS::Matix::PWM object from a database: <p>(See documentation of individual TFBS::DB::* modules to learn how to connect to different types of pattern databases and retrieve TFBS::Matrix::* objects from them.)</p>  <pre>    my $db_obj = TFBS::DB::JASPAR2-&gt;new
                    (-connect =&gt; [&quot;dbi:mysql:JASPAR2:myhost&quot;,
                                  &quot;myusername&quot;, &quot;mypassword&quot;]);
    my $pwm = $db_obj-&gt;get_Matrix_by_ID(&quot;M0001&quot;, &quot;PWM&quot;);
    # or
    my $pwm = $db_obj-&gt;get_Matrix_by_name(&quot;MyProfile&quot;, &quot;PWM&quot;);
    </pre> </li> <li>retrieving list of individual TFBS::Matrix::PWM objects from a TFBS::MatrixSet object <p>(see decumentation of TFBS::MatrixSet to learn how to create objects for storage and manipulation of multiple matrices)</p>  <pre>    my @pwm_list = $matrixset-&gt;all_patterns(-sort_by=&gt;&quot;name&quot;);
    </pre> </li> <li>scanning a nucleotide sequence with a matrix  <pre>    my $siteset = $pwm-&gt;search_seq(-file      =&gt;&quot;myseq.fa&quot;,
                                   -threshold =&gt; &quot;80%&quot;);
    </pre> </li> <li>scanning a pairwise alignment with a matrix  <pre>    my $site_pair_set = $pwm-&gt;search_aln(-file      =&gt;&quot;myalign.aln&quot;,
                                         -threshold =&gt; &quot;80%&quot;,
                                         -cutoff    =&gt; &quot;70%&quot;,
                                         -window    =&gt; 50);
    </pre> </li>
</ul><h2>DESCRIPTION</h2>
<p>TFBS::Matrix::PWM is a class whose instances are objects representing position weight matrices (PWMs). A PWM is normally calculated from a raw position frequency matrix (see TFBS::Matrix::PFM for the explanation of position frequency matrices). For example, given the following position frequency matrix:</p>

<pre>    A:[ 12     3     0     0     4     0  ]
    C:[  0     0     0    11     7     0  ]
    G:[  0     9    12     0     0     0  ]
    T:[  0     0     0     1     1    12  ]
</pre>
<p>The standard computational procedure is applied to convert it into the following position weight matrix:</p>

<pre>    A:[ 0.61 -3.16  1.83 -3.16  1.21 -0.06]
    C:[-0.15 -2.57 -3.16 -3.16 -2.57 -1.83]
    G:[-1.57  1.85 -2.57 -1.34 -1.57  1.14]
    T:[ 0.31 -3.16 -2.57  1.76  0.24 -0.83]
</pre>
<p>which contains the &quot;weights&quot; associated with the occurrence of each nucleotide at the given position in a pattern.</p>
<p>A TFBS::Matrix::PWM object is equipped with methods to search nucleotide sequences and pairwise alignments of nucleotide sequences with the pattern they represent, and return a set of sites in nucleotide sequence (a TFBS::SiteSet object for single sequence search, and a TFBS::SitePairSet for the alignment search).</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $pwm = TFBS::Matrix::PWM-&gt;new(%args)
 Function: constructor for the TFBS::Matrix::PWM object
 Returns : a new TFBS::Matrix::PWM object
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
</pre> <h3>search_seq</h3>
<pre> Title   : search_seq
 Usage   : my $siteset = $pwm-&gt;search_seq(%args)
 Function: scans a nucleotide sequence with the pattern represented
           by the PWM
 Returns : a TFBS::SiteSet object
 Args    : # you must specify either one of the following three:
           -file,       # the name od a fasta file (single sequence)
              #or
           -seqobj      # a Bio::Seq object
                        # (more accurately, a Bio::PrimarySeqobject or a
                        #  subclass thereof)
              #or
           -seqstring # a string containing the sequence
           -threshold,  # minimum score for the hit, either absolute
                        # (e.g. 11.2) or relative (e.g. &quot;75%&quot;)
                        # OPTIONAL: default &quot;80%&quot;
           -subpart     # subpart of the sequence to search, given as
                        # -subpart =&gt; { start =&gt; 140,
                        #               end   =&gt; 180 }
                        # where start and end are coordinates in the
                        # sequence; the coordinate range is interpreted
                        # in the BioPerl tradition (1-based, inclusive)
                        # OPTIONAL: by default searches entire alignment
</pre> <h3>search_aln</h3>
<pre> Title   : search_aln
 Usage   : my $site_pair_set = $pwm-&gt;search_aln(%args)
 Function: Scans a pairwise alignment of nucleotide sequences
           with the pattern represented by the PWM: it reports only
           those hits that are present in equivalent positions of both
           sequences and exceed a specified threshold score in both, AND
           are found in regions of the alignment above the specified
           conservation cutoff value.
 Returns : a TFBS::SitePairSet object
 Args    : # you must specify either one of the following three:
           -file,       # the name of the alignment file in Clustal
                               format
              #or
           -alignobj      # a Bio::SimpleAlign object
                        # (more accurately, a Bio::PrimarySeqobject or a
                        #  subclass thereof)
              #or
           -alignstring # a multi-line string containing the alignment
                        # in clustal format
           #############
           -threshold,  # minimum score for the hit, either absolute
                        # (e.g. 11.2) or relative (e.g. &quot;75%&quot;)
                        # OPTIONAL: default &quot;80%&quot;
           -window,     # size of the sliding window (inn nucleotides)
                        # for calculating local conservation in the
                        # alignment
                        # OPTIONAL: default 50
           -cutoff      # conservation cutoff (%) for including the
                        # region in the results of the pattern search
                        # OPTIONAL: default &quot;70%&quot;
           -subpart     # subpart of the alignment to search, given as e.g.
                        # -subpart =&gt; { relative_to =&gt; 1,
                        #               start       =&gt; 140,
                        #               end         =&gt; 180 }
                        # where start and end are coordinates in the
                        # sequence indicated by relative_to (1 for the
                        # 1st sequence in the alignment, 2 for the 2nd)
                        # OPTIONAL: by default searches entire alignment
           -conservation
                        # conservation profile, a TFBS::ConservationProfile
                        # OPTIONAL: by default the conservation profile is
                        # computed internally on the fly (less efficient)
</pre> <h3>name</h3> <h3>ID</h3> <h3>class</h3> <h3>matrix</h3> <h3>length</h3> <h3>revcom</h3> <h3>rawprint</h3> <h3>prettyprint</h3>
<p>The above methods are common to all matrix objects. Please consult TFBS::Matrix to find out how to use them.</p>
