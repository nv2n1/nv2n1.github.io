---
title: "Bio::Align::DNAStatistics(3)"
name: "bio-align-dnastatistics"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-align-dnastatistics/"
description: "Bio::Align::DNAStatistics – Calculate some statistics for a DNA alignment"
---

<p>Bio::Align::DNAStatistics – Calculate some statistics for a DNA alignment</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::AlignIO;
  use Bio::Align::DNAStatistics;
  my $stats = Bio::Align::DNAStatistics-&gt;new();
  my $alignin = Bio::AlignIO-&gt;new(-format =&gt; 'emboss',
                                 -file   =&gt; 't/data/insulin.water');
  my $aln = $alignin-&gt;next_aln;
  my $jcmatrix = $stats-&gt;distance(-align =&gt; $aln, 
                                  -method =&gt; 'Jukes-Cantor');
  print $jcmatrix-&gt;print_matrix;
  ## and for measurements of synonymous /nonsynonymous substitutions ##
  my $in = Bio::AlignIO-&gt;new(-format =&gt; 'fasta',
                            -file   =&gt; 't/data/nei_gojobori_test.aln');
  my $alnobj = $in-&gt;next_aln;
  my ($seq1id,$seq2id) = map { $_-&gt;display_id } $alnobj-&gt;each_seq;
  my $results = $stats-&gt;calc_KaKs_pair($alnobj, $seq1id, $seq2id);
  print "comparing ".$results-&gt;[0]{'Seq1'}." and ".$results-&gt;[0]{'Seq2'}."\n";
  for (sort keys %{$results-&gt;[0]} ){
      next if /Seq/;
      printf("%-9s %.4f \n",$_ , $results-&gt;[0]{$_});
  }
  my $results2 = $stats-&gt;calc_all_KaKs_pairs($alnobj);
  for my $an (@$results2){
      print "comparing ". $an-&gt;{'Seq1'}." and ". $an-&gt;{'Seq2'}. " \n";
      for (sort keys %$an ){
          next if /Seq/;
          printf("%-9s %.4f \n",$_ , $an-&gt;{$_});
      }
      print "\n\n";
  }
  my $result3 = $stats-&gt;calc_average_KaKs($alnobj, 1000);
  for (sort keys %$result3 ){
      next if /Seq/;
      printf("%-9s %.4f \n",$_ , $result3-&gt;{$_});
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object contains routines for calculating various statistics and distances for DNA alignments. The routines are not well tested and do contain errors at this point. Work is underway to correct them, but do not expect this code to give you the right answer currently! Use dnadist/distmat in the PHLYIP or EMBOSS packages to calculate the distances.</p>
<p>Several different distance method calculations are supported. Listed in brackets are the pattern which will match</p>
<ul> <li>JukesCantor [jc|jukes|jukescantor|jukes-cantor]</li> <li>Uncorrected [jcuncor|uncorrected]</li> <li>F81 [f81|felsenstein]</li> <li>Kimura [k2|k2p|k80|kimura]</li> <li>Tamura [t92|tamura|tamura92]</li> <li>F84 [f84|felsenstein84]</li> <li>TajimaNei [tajimanei|tajima\-nei]</li> <li>JinNei [jinnei|jin\-nei] (not implemented)</li>
</ul>
<p>There are also three methods to calculate the ratio of synonymous to non-synonymous mutations. All are implementations of the Nei-Gojobori evolutionary pathway method and use the Jukes-Cantor method of nucleotide substitution. This method works well so long as the nucleotide frequencies are roughly equal and there is no significant transition/transversion bias. In order to use these methods there are several pre-requisites for the alignment.</p>
<dl> 
<dt>1.</dt> 
<dd>DNA alignment must be based on protein alignment. Use the subroutine &quot;aa_to_dna_aln&quot; in Bio::Align::Utilities to achieve this.</dd> 
<dt>2.</dt> 
<dd>Therefore alignment gaps must be in multiples of 3 (representing an aa deletion/insertion) and at present must be indicated by a '-' symbol.</dd> 
<dt>3.</dt> 
<dd>Alignment must be solely of coding region and be in reading frame 0 to achieve meaningful results</dd> 
<dt>4.</dt> 
<dd>Alignment must therefore be a multiple of 3 nucleotides long.</dd> 
<dt>5.</dt> 
<dd>All sequences must be the same length (including gaps). This should be the case anyway if the sequences have been automatically aligned using a program like Clustal.</dd> 
<dt>6.</dt> 
<dd>Only the standard codon alphabet is supported at present.</dd>
</dl>
<p><b>calc_KaKs_pair()</b> calculates a number of statistics for a named pair of sequences in the alignment.</p>
<p><b>calc_all_KaKs_pairs()</b> calculates these statistics for all pairwise comparisons in an MSA. The statistics returned are:</p>
<ul> <li>S_d - Number of synonymous mutations between the 2 sequences.</li> <li>N_d - Number of non-synonymous mutations between the 2 sequences.</li> <li>S - Mean number of synonymous sites in both sequences.</li> <li>N - mean number of synonymous sites in both sequences.</li> <li>P_s - proportion of synonymous differences in both sequences given by P_s = S_d/S.</li> <li>P_n - proportion of non-synonymous differences in both sequences given by P_n = S_n/S.</li> <li>D_s - estimation of synonymous mutations per synonymous site (by Jukes-Cantor).</li> <li>D_n - estimation of non-synonymous mutations per non-synonymous site (by Jukes-Cantor).</li> <li>D_n_var - estimation of variance of D_n .</li> <li>D_s_var - estimation of variance of S_n.</li> <li>z_value - calculation of z value.Positive value indicates D_n &gt; D_s, negative value indicates D_s &gt; D_n.</li>
</ul>
<p>The statistics returned by calc_average_KaKs are:</p>
<ul> <li>D_s - Average number of synonymous mutations/synonymous site.</li> <li>D_n - Average number of non-synonymous mutations/non-synonymous site.</li> <li>D_s_var - Estimated variance of Ds from bootstrapped alignments.</li> <li>D_n_var - Estimated variance of Dn from bootstrapped alignments.</li> <li>z_score - calculation of z value. Positive value indicates D_n &gt;D_s, negative values vice versa.</li>
</ul>
<p>The design of the code is based around the explanation of the Nei-Gojobori algorithm in the excellent book &quot;Molecular Evolution and Phylogenetics&quot; by Nei and Kumar, published by Oxford University Press. The methods have been tested using the worked example 4.1 in the book, and reproduce those results. If people like having this sort of analysis in BioPerl other methods for estimating Ds and Dn can be provided later.</p>
<p>Much of the DNA distance code is based on implementations in EMBOSS (Rice et al, www.emboss.org) [distmat.c] and PHYLIP (J. Felsenstein et al) [dnadist.c]. Insight also gained from Eddy, Durbin, Krogh, &amp; Mitchison.</p> <h2>REFERENCES</h2>
<ul> <li>D_JukesCantor <p>&quot;Phylogenetic Inference&quot;, Swoffrod, Olsen, Waddell and Hillis, in Mol. Systematics, 2nd ed, 1996, Ch 11. Derived from &quot;Evolution of Protein Molecules&quot;, Jukes &amp; Cantor, in Mammalian Prot. Metab., III, 1969, pp. 21-132.</p> </li> <li>D_Tamura <p>K Tamura, Mol. Biol. Evol. 1992, 9, 678.</p> </li> <li>D_Kimura <p>M Kimura, J. Mol. Evol., 1980, 16, 111.</p> </li> <li>JinNei <p>Jin and Nei, Mol. Biol. Evol. 82, 7, 1990.</p> </li> <li>D_TajimaNei <p>Tajima and Nei, Mol. Biol. Evol. 1984, 1, 269.</p> </li>
</ul> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-AT-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Richard Adams, richard.adams@ed.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Align::DNAStatistics-&gt;new();
 Function: Builds a new Bio::Align::DNAStatistics object 
 Returns : Bio::Align::DNAStatistics
 Args    : none
</pre> <h3>distance</h3>
<pre> Title   : distance
 Usage   : my $distance_mat = $stats-&gt;distance(-align  =&gt; $aln, 
                                               -method =&gt; $method);
 Function: Calculates a distance matrix for all pairwise distances of
           sequences in an alignment.
 Returns : L&lt;Bio::Matrix::PhylipDist&gt; object
 Args    : -align  =&gt; Bio::Align::AlignI object
           -method =&gt; String specifying specific distance method 
                      (implementing class may assume a default)
See also: L&lt;Bio::Matrix::PhylipDist&gt;
</pre> <h3>available_distance_methods</h3>
<pre> Title   : available_distance_methods
 Usage   : my @methods = $stats-&gt;available_distance_methods();
 Function: Enumerates the possible distance methods
 Returns : Array of strings
 Args    : none
</pre> <h3>D - distance methods</h3> <h3>D_JukesCantor</h3>
<pre> Title   : D_JukesCantor
 Usage   : my $d = $stat-&gt;D_JukesCantor($aln)
 Function: Calculates D (pairwise distance) between 2 sequences in an 
           alignment using the Jukes-Cantor 1 parameter model. 
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
           double - gap penalty
</pre> <h3>D_F81</h3>
<pre> Title   : D_F81
 Usage   : my $d = $stat-&gt;D_F81($aln)
 Function: Calculates D (pairwise distance) between 2 sequences in an 
           alignment using the Felsenstein 1981 distance model. 
           Relaxes the assumption of equal base frequencies that is
           in JC.
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
</pre> <h3>D_Uncorrected</h3>
<pre> Title   : D_Uncorrected
 Usage   : my $d = $stats-&gt;D_Uncorrected($aln)
 Function: Calculate a distance D, no correction for multiple substitutions 
           is used.  In rare cases where sequences may not overlap, 'NA' is
           substituted for the distance.
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; (DNA Alignment)
           [optional] gap penalty
</pre> <h3>D_Kimura</h3>
<pre> Title   : D_Kimura
 Usage   : my $d = $stat-&gt;D_Kimura($aln)
 Function: Calculates D (pairwise distance) between all pairs of sequences 
           in an alignment using the Kimura 2 parameter model.
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
</pre> <h3>D_Kimura_variance</h3>
<pre> Title   : D_Kimura
 Usage   : my $d = $stat-&gt;D_Kimura_variance($aln)
 Function: Calculates D (pairwise distance) between all pairs of sequences 
           in an alignment using the Kimura 2 parameter model.
 Returns : array of 2 L&lt;Bio::Matrix::PhylipDist&gt;,
           the first is the Kimura distance and the second is
           a matrix of variance V(K)
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
</pre> <h3>D_Tamura</h3>
<pre> Title   : D_Tamura
 Usage   : Calculates D (pairwise distance) between 2 sequences in an 
           alignment using Tamura 1992 distance model. 
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
</pre> <h3>D_F84</h3>
<pre> Title   : D_F84
 Usage   : my $d = $stat-&gt;D_F84($aln)
 Function: Calculates D (pairwise distance) between 2 sequences in an 
           alignment using the Felsenstein 1984 distance model. 
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
           [optional] double - gap penalty
</pre> <h3>D_TajimaNei</h3>
<pre> Title   : D_TajimaNei
 Usage   : my $d = $stat-&gt;D_TajimaNei($aln)
 Function: Calculates D (pairwise distance) between 2 sequences in an 
           alignment using the TajimaNei 1984 distance model. 
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : Bio::Align::AlignI of DNA sequences
</pre> <h3>D_JinNei</h3>
<pre> Title   : D_JinNei
 Usage   : my $d = $stat-&gt;D_JinNei($aln)
 Function: Calculates D (pairwise distance) between 2 sequences in an 
           alignment using the Jin-Nei 1990 distance model. 
 Returns : L&lt;Bio::Matrix::PhylipDist&gt;
 Args    : L&lt;Bio::Align::AlignI&gt; of DNA sequences
</pre> <h3>transversions</h3>
<pre> Title   : transversions
 Usage   : my $transversions = $stats-&gt;transversion($aln);
 Function: Calculates the number of transversions between two sequences in 
           an alignment
 Returns : integer
 Args    : Bio::Align::AlignI
</pre> <h3>transitions</h3>
<pre> Title   : transitions
 Usage   : my $transitions = Bio::Align::DNAStatistics-&gt;transitions($aln);
 Function: Calculates the number of transitions in a given DNA alignment
 Returns : integer representing the number of transitions
 Args    : Bio::Align::AlignI object
</pre> <h3>Data Methods</h3> <h3>pairwise_stats</h3>
<pre> Title   : pairwise_stats
 Usage   : $obj-&gt;pairwise_stats($newval)
 Function: 
 Returns : value of pairwise_stats
 Args    : newvalue (optional)
</pre> <h3>calc_KaKs_pair</h3>
<pre> Title    : calc_KaKs_pair
 Useage   : my $results = $stats-&gt;calc_KaKs_pair($alnobj,
            $name1, $name2).
 Function : calculates Nei-Gojobori statistics for pairwise 
            comparison.
 Args     : A Bio::Align::AlignI compliant object such as a 
            Bio::SimpleAlign object, and 2 sequence name strings.
 Returns  : a reference to a hash of statistics with keys as 
            listed in Description.
</pre> <h3>calc_all_KaKs_pairs</h3>
<pre> Title    : calc_all_KaKs_pairs
 Useage   : my $results2 = $stats-&gt;calc_KaKs_pair($alnobj).
 Function : Calculates Nei_gojobori statistics for all pairwise
            combinations in sequence.
 Arguments: A Bio::Align::ALignI compliant object such as
            a Bio::SimpleAlign object.
 Returns  : A reference to an array of hashes of statistics of
            all pairwise comparisons in the alignment.
</pre> <h3>calc_average_KaKs</h3>
<pre> Title    : calc_average_KaKs.  
 Useage   : my $res= $stats-&gt;calc_average_KaKs($alnobj, 1000).
 Function : calculates Nei_Gojobori stats for average of all 
            sequences in the alignment.
 Args     : A Bio::Align::AlignI compliant object such as a
            Bio::SimpleAlign object, number of bootstrap iterations
            (default 1000).
 Returns  : A reference to a hash of statistics as listed in Description.
</pre> <h3>get_syn_changes</h3>
<pre> Title   : get_syn_changes
 Usage   : Bio::Align::DNAStatitics-&gt;get_syn_changes
 Function: Generate a hashref of all pairwise combinations of codns
           differing by 1
 Returns : Symetic matrix using hashes
           First key is codon
           and each codon points to a hashref of codons
           the values of which describe type of change.
           my $type = $hash{$codon1}-&gt;{$codon2};
           values are :
             1   synonymous
             0   non-syn
            -1   either codon is a stop codon
 Args    : none
</pre> <h3>dnds_pattern_number</h3>
<pre> Title   : dnds_pattern_number
 Usage   : my $patterns = $stats-&gt;dnds_pattern_number($alnobj);
 Function: Counts the number of codons with no gaps in the MSA
 Returns : Number of codons with no gaps ('patterns' in PAML notation)
 Args    : A Bio::Align::AlignI compliant object such as a
            Bio::SimpleAlign object.
</pre>
