---
title: "TFBS::Matrix::Alignment(3)"
name: "tfbs-matrix-alignment"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-matrix-alignment/"
description: "TFBS::Matrix::Alignment – class for alignment of PFM objects"
---

<p>TFBS::Matrix::Alignment – class for alignment of PFM objects</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>•</dt> 
<dd>Making an alignment: (See documentation of individual TFBS::DB::* modules to learn how to connect to different types of pattern databases and retrieve TFBS::Matrix::* objects from them.)  <pre>    my $db_obj = TFBS::DB::JASPAR2-&gt;new
                    (-connect =&gt; [&quot;dbi:mysql:JASPAR2:myhost&quot;,
                                  &quot;myusername&quot;, &quot;mypassword&quot;]);
    my $pfm1 = $db_obj-&gt;get_Matrix_by_ID(&quot;M0001&quot;, &quot;PFM&quot;);
    my $pfm2 = $db_obj-&gt;get_Matrix_by_ID(&quot;M0002&quot;, &quot;PFM&quot;);
    
    my $alignment= new TFBS::Matrix::Alignment(
                                      -pfm1=&gt;$pfm1,
                                      -pfm2=&gt;$pfm2,
                                      -binary=&gt;&quot;/TFBS/Ext/matrix_aligner&quot;,
                                    );
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>TFBS::Matrix::Alignment is a class for representing and performing pairwise alignments of profiles (in the form of TFBS::PFM objects) Alignments are preformed using a semi-global variant of the Needleman-Wunsch algorithm that only permits the opening of one internal gap. Fore reference, the algorithm is described in Sandelin et al Funct Integr Genomics. 2003 Jun 25</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $alignment = TFBS::Matrix::Alignment-&gt;new(%args)
 Function: constructor for the TFBS::Matrix::Alignment object
 Returns : a new TFBS::Matrix::Alignment object
 Args    : # you must specify:
 
           -pfm1,      # a TFBS::Matrix::PFM object
           -pfm2,      # another TFBS::Matrix::PFM object
            -binary,  # a valid path to the comparison algorithm (matrixalign)
           
           
           #######
 
           -ext_penalty            #OPTIONAL gap extension penalty in Needleman-Wunsch
                                    algorithmstring. Default 0.01
           -open_penalty,          #OPTIONAL gap opening penalty in Needleman-Wunsch
                                    algorithmstring. Default 3.0
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : my $score = $alignmentobject-&gt;score();
 Function: access an alignment score (where each aligned position can contribute max 2)
 Returns : a floating point number
 Args    : none
</pre> <h3>score</h3>
<pre> Title   : gaps
 Usage   : my $nr_of_gaps = $alignmentobject-&gt;gaps();
 Function: access the number of gaps in an alignment
 Returns : an integer
 Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $length = $alignmentobject-&gt;length();
 Function: access the length of an alignment (ie thenumber of aligned positions)
 Returns : an integer
 Args    : none
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : my $strand = $alignmentobject-&gt;strand();
 Function: access the oriantation of the aligned patterns:
           ++= oriented as input
           +-= second pattern is reverse-complemented    
 Returns : a string
 Args    : none
</pre> <h3>alignment</h3>
<pre> Title   : alignment
 Usage   : my $alignment_string = $alignmentobject-&gt;alignment();
 Function: access a string describing the alignment
 Returns : an string, where each number refers to a position in respective PFM.
 Position numbering is according to orientation: ie if the second profile is
 reversed, position 1 corresponds to the last position in the input profile.
 Gaps are denoted as - .
 RXR-VDR           -       1       2       3       -     4      5     -
 PPARgamma-RXRal   1       2       3       4       5     6      7     8
 Args    : none
</pre> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 39:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
