---
title: "Bio::Search::HSP::GenericHSP(3)"
name: "bio-search-hsp-generichsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-generichsp/"
description: "Bio::Search::HSP::GenericHSP – A \"Generic\" implementation of a High Scoring Pair"
---

<p>Bio::Search::HSP::GenericHSP – A &quot;Generic&quot; implementation of a High Scoring Pair</p> <h2>SYNOPSIS</h2>
<pre><code>    my $hsp = Bio::Search::HSP::GenericHSP-&gt;new( -algorithm =&gt; 'blastp',
                                                -evalue    =&gt; '1e-30',
                                                );
    $r_type = $hsp-&gt;algorithm;
    $pvalue = $hsp-&gt;p();
    $evalue = $hsp-&gt;evalue();
    $frac_id = $hsp-&gt;frac_identical( ['query'|'hit'|'total'] );
    $frac_cons = $hsp-&gt;frac_conserved( ['query'|'hit'|'total'] );
    $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
    $qseq = $hsp-&gt;query_string;
    $hseq = $hsp-&gt;hit_string;
    $homo_string = $hsp-&gt;homology_string;
    $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
    $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
    $rank = $hsp-&gt;rank;</code></pre><p># TODO: Describe how to configure a SearchIO stream so that it generates # GenericHSP objects.</p><h2>DESCRIPTION</h2>
<p>This implementation is &quot;Generic&quot;, meaning it is is suitable for holding information about High Scoring pairs from most Search reports such as BLAST and FastA. Specialized objects can be derived from this.</p>
<p>Unless you're writing a parser, you won't ever need to create a GenericHSP or any other HSPI-implementing object. If you use the SearchIO system, HSPI objects are created automatically from a SearchIO stream which returns Bio::Search::Result::ResultI objects and you get the HSPI objects via the ResultI API.</p>
<p>For documentation on what you can do with GenericHSP (and other HSPI objects), please see the API documentation in Bio::Search::HSP::HSPI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich and Steve Chervitz</h2>
<p>Email jason-at-bioperl.org Email sac-at-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::HSP::GenericHSP-&gt;new();
 Function: Builds a new Bio::Search::HSP::GenericHSP object
 Returns : Bio::Search::HSP::GenericHSP
 Args    : -algorithm =&gt; algorithm used (BLASTP, TBLASTX, FASTX, etc)
           -evalue    =&gt; evalue
           -pvalue    =&gt; pvalue
           -bits      =&gt; bit value for HSP
           -score     =&gt; score value for HSP (typically z-score but depends on
                                              analysis)
           -hsp_length=&gt; Length of the HSP (including gaps)
           -identical =&gt; # of residues that that matched identically
           -percent_identity =&gt; (optional) percent identity
           -conserved =&gt; # of residues that matched conservatively
                           (only protein comparisons;
                            conserved == identical in nucleotide comparisons)
           -hsp_gaps   =&gt; # of gaps in the HSP
           -query_gaps =&gt; # of gaps in the query in the alignment
           -hit_gaps   =&gt; # of gaps in the subject in the alignment
           -query_name  =&gt; HSP Query sequence name (if available)
           -query_start =&gt; HSP Query start (in original query sequence coords)
           -query_end   =&gt; HSP Query end (in original query sequence coords)
           -query_length=&gt; total length of the query sequence
           -query_seq   =&gt; query sequence portion of the HSP
           -query_desc  =&gt; textual description of the query
           -hit_name    =&gt; HSP Hit sequence name (if available)
           -hit_start   =&gt; HSP Hit start (in original hit sequence coords)
           -hit_end     =&gt; HSP Hit end (in original hit sequence coords)
           -hit_length  =&gt; total length of the hit sequence
           -hit_seq     =&gt; hit sequence portion of the HSP
           -hit_desc    =&gt; textual description of the hit
           -homology_seq=&gt; homology sequence for the HSP
           -hit_frame   =&gt; hit frame (only if hit is translated protein)
           -query_frame =&gt; query frame (only if query is translated protein)
           -rank        =&gt; HSP rank
           -links       =&gt; HSP links information (WU-BLAST only)
           -hsp_group   =&gt; HSP Group informat (WU-BLAST only)
           -gap_symbol  =&gt; symbol representing a gap (default = '-')
           -hit_features=&gt; string of features found in or near HSP hit
                           region (reported in some BLAST text output,
                           v. 2.2.13 and up)
           -stranded    =&gt; If the algorithm isn't known (i.e. defaults to
                           'generic'), setting this will indicate start/end
                           coordinates are to be used to determine the strand
                           for 'query', 'subject', 'hit', 'both', or 'none'
                           (default = 'none')
</pre> <h3>Bio::Search::HSP::HSPI methods</h3>
<p>Implementation of Bio::Search::HSP::HSPI methods follow</p> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : my $r_type = $hsp-&gt;algorithm
 Function: Obtain the name of the algorithm used to obtain the HSP
 Returns : string (e.g., BLASTP)
 Args    : [optional] scalar string to set value
</pre> <h3>pvalue</h3>
<pre> Title   : pvalue
 Usage   : my $pvalue = $hsp-&gt;pvalue();
 Function: Returns the P-value for this HSP or undef
 Returns : float or exponential (2e-10)
           P-value is not defined with NCBI Blast2 reports.
 Args    : [optional] numeric to set value
</pre> <h3>evalue</h3>
<pre> Title   : evalue
 Usage   : my $evalue = $hsp-&gt;evalue();
 Function: Returns the e-value for this HSP
 Returns : float or exponential (2e-10)
 Args    : [optional] numeric to set value
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : my $frac_id = $hsp-&gt;frac_identical( ['query'|'hit'|'total'] );
 Function: Returns the fraction of identitical positions for this HSP
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : arg 1:  'query' = num identical / length of query seq (without gaps)
                   'hit'   = num identical / length of hit seq (without gaps)
                             synonyms: 'sbjct', 'subject'
                   'total' = num identical / length of alignment (with gaps)
                             synonyms: 'hsp'
                   default = 'total'
           arg 2: [optional] frac identical value to set for the type requested
 Note    : for translated sequences, this adjusts the length accordingly
</pre> <h3>frac_conserved</h3>
<pre> Title    : frac_conserved
 Usage    : my $frac_cons = $hsp-&gt;frac_conserved( ['query'|'hit'|'total'] );
 Function : Returns the fraction of conserved positions for this HSP.
            This is the fraction of symbols in the alignment with a
            positive score.
 Returns : Float in range 0.0 -&gt; 1.0
 Args    : arg 1: 'query' = num conserved / length of query seq (without gaps)
                  'hit'   = num conserved / length of hit seq (without gaps)
                             synonyms: 'sbjct', 'subject'
                  'total' = num conserved / length of alignment (with gaps)
                             synonyms: 'hsp'
                  default = 'total'
           arg 2: [optional] frac conserved value to set for the type requested
</pre> <h3>gaps</h3>
<pre> Title    : gaps
 Usage    : my $gaps = $hsp-&gt;gaps( ['query'|'hit'|'total'] );
 Function : Get the number of gap characters in the query, hit, or total alignment.
 Returns  : Integer, number of gaps or 0 if none
 Args     : arg 1: 'query' = num gap characters in query seq
                   'hit'   = num gap characters in hit seq; synonyms: 'sbjct', 'subject'
                   'total' = num gap characters in whole alignment;  synonyms: 'hsp'
                   default = 'total'
            arg 2: [optional] integer gap value to set for the type requested
</pre> <h3>query_string</h3>
<pre> Title   : query_string
 Usage   : my $qseq = $hsp-&gt;query_string;
 Function: Retrieves the query sequence of this HSP as a string
 Returns : string
 Args    : [optional] string to set for query sequence
</pre> <h3>hit_string</h3>
<pre> Title   : hit_string
 Usage   : my $hseq = $hsp-&gt;hit_string;
 Function: Retrieves the hit sequence of this HSP as a string
 Returns : string
 Args    : [optional] string to set for hit sequence
</pre> <h3>homology_string</h3>
<pre> Title   : homology_string
 Usage   : my $homo_string = $hsp-&gt;homology_string;
 Function: Retrieves the homology sequence for this HSP as a string.
         : The homology sequence is the string of symbols in between the
         : query and hit sequences in the alignment indicating the degree
         : of conservation (e.g., identical, similar, not similar).
 Returns : string
 Args    : [optional] string to set for homology sequence
</pre> <h3>consensus_string</h3>
<pre> Title   : consensus_string
 Usage   : my $cs_string = $hsp-&gt;consensus_string;
 Function: Retrieves the consensus structure line for this HSP as a string (HMMER).
         : If the model had any consensus structure or reference line annotation
         : that it inherited from a multiple alignment (#=GC SS cons,
         : #=GC RF annotation in Stockholm files), that information is shown
         : as CS or RF annotation line.
 Returns : string
 Args    : [optional] string to set for consensus structure
</pre> <h3>posterior_string</h3>
<pre> Title   : posterior_string
 Usage   : my $pp_string = $hsp-&gt;posterior_string;
 Function: Retrieves the posterior probability line for this HSP as a string (HMMer3).
         : The posterior probability is the string of symbols at the bottom
         : of the alignment indicating the expected accuracy of each aligned residue.
         : A 0 means 0-5%, 1 means 5-15%, and so on; 9 means 85-95%,
         : and a * means 95-100% posterior probability.
 Returns : string
 Args    : [optional] string to set for posterior probability
</pre> <h3>length</h3>
<pre> Title    : length
 Usage    : my $len = $hsp-&gt;length( ['query'|'hit'|'total'] );
 Function : Returns the length of the query or hit in the alignment
            (without gaps)
            or the aggregate length of the HSP (including gaps;
            this may be greater than either hit or query )
 Returns  : integer
 Args     : arg 1: 'query' = length of query seq (without gaps)
                   'hit'   = length of hit seq (without gaps) (synonyms: sbjct, subject)
                   'total' = length of alignment (with gaps)
                   default = 'total'
            arg 2: [optional] integer length value to set for specific type
</pre> <h3>hsp_length</h3>
<pre> Title   : hsp_length
 Usage   : my $len = $hsp-&gt;hsp_length()
 Function: shortcut  length('hsp')
 Returns : floating point between 0 and 100
 Args    : none
</pre> <h3>percent_identity</h3>
<pre> Title   : percent_identity
 Usage   : my $percentid = $hsp-&gt;percent_identity()
 Function: Returns the calculated percent identity for an HSP
 Returns : floating point between 0 and 100
 Args    : none
</pre> <h3>frame</h3>
<pre> Title   : frame
 Usage   : my ($qframe, $hframe) = $hsp-&gt;frame('list',$queryframe,$subjectframe)
 Function: Set the Frame for both query and subject and insure that
           they agree.
           This overrides the frame() method implementation in
           FeaturePair.
 Returns : array of query and subject frame if return type wants an array
           or query frame if defined or subject frame if not defined
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the frame of the subject (default)
           'query' to retrieve the query frame 
           'list' or 'array' to retrieve both query and hit frames together
 Note    : Frames are stored in the GFF way (0-2) not 1-3
           as they are in BLAST (negative frames are deduced by checking
                                 the strand of the query or hit)
</pre> <h3>get_aln</h3>
<pre> Title   : get_aln
 Usage   : my $aln = $hsp-&gt;gel_aln
 Function: Returns a L&lt;Bio::SimpleAlign&gt; object representing the HSP alignment
 Returns : L&lt;Bio::SimpleAlign&gt;
 Args    : none
</pre> <h3>num_conserved</h3>
<pre> Title   : num_conserved
 Usage   : $obj-&gt;num_conserved($newval)
 Function: returns the number of conserved residues in the alignment
 Returns : integer
 Args    : integer (optional)
</pre> <h3>num_identical</h3>
<pre> Title   : num_identical
 Usage   : $obj-&gt;num_identical($newval)
 Function: returns the number of identical residues in the alignment
 Returns : integer
 Args    : integer (optional)
</pre> <h3>rank</h3>
<pre> Usage     : $hsp-&gt;rank( [string] );
 Purpose   : Get the rank of the HSP within a given Blast hit.
 Example   : $rank = $hsp-&gt;rank;
 Returns   : Integer (1..n) corresponding to the order in which the HSP
             appears in the BLAST report.
</pre> <h3>seq_inds</h3>
<pre> Title   : seq_inds
 Purpose   : Get a list of residue positions (indices) for all identical
           : or conserved residues in the query or sbjct sequence.
 Example   : @s_ind = $hsp-&gt;seq_inds('query', 'identical');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved-not-identical');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved', 1);
 Returns   : List of integers
           : May include ranges if collapse is true.
 Argument  : seq_type  = 'query' or 'hit' or 'sbjct'  (default = query)
           :  ('sbjct' is synonymous with 'hit')
           : class     = 'identical' - identical positions
           :             'conserved' - conserved positions
           :             'nomatch'   - mismatched residue or gap positions
           :             'mismatch'  - mismatched residue positions (no gaps)
           :             'gap'       - gap positions only
           :             'frameshift'- frameshift positions only
           :             'conserved-not-identical' - conserved positions w/o 
           :                            identical residues
           :             The name can be shortened to 'id' or 'cons' unless
           :             the name is .  The default value is
           :             'identical'
           :
           : collapse  = boolean, if true, consecutive positions are merged
           :             using a range notation, e.g., &quot;1 2 3 4 5 7 9 10 11&quot;
           :             collapses to &quot;1-5 7 9-11&quot;. This is useful for
           :             consolidating long lists. Default = no collapse.
           :
 Throws    : n/a.
 Comments  : For HSPs partially or completely derived from translated sequences
           : (TBLASTN, BLASTX, TBLASTX, or similar), some positional data
           : cannot easily be attributed to a single position (i.e. the 
           : positional data is ambiguous).  In these cases all three codon 
           : positions are reported.  Under these conditions you can check 
           : ambiguous_seq_inds() to determine whether the query, subject, 
           : or both are ambiguous.
           :
See Also   : L&lt;Bio::Search::SearchUtils::collapse_nums()|Bio::Search::SearchUtils&gt;,
             L&lt;Bio::Search::Hit::HitI::seq_inds()|Bio::Search::Hit::HitI&gt;
</pre> <h3>ambiguous_seq_inds</h3>
<pre> Title     : ambiguous_seq_inds
 Purpose   : returns a string denoting whether sequence indices for query, 
           : subject, or both are ambiguous
 Returns   : String; 'query', 'subject', 'query/subject', or empty string ''
 Argument  : none
 Comments  : For HSPs partially or completely derived from translated sequences
           : (TBLASTN, BLASTX, TBLASTX, or similar), some positional data
           : cannot easily be attributed to a single position (i.e. the 
           : positional data is ambiguous).  In these cases all three codon 
           : positions are reported when using seq_inds().  Under these
           : conditions you can check ambiguous_seq_inds() to determine whether
           : the query, subject, or both are ambiguous.
See Also   : L&lt;Bio::Search::Hit::HSPI::seq_inds()&gt;
</pre> <h3>Inherited from Bio::SeqFeature::SimilarityPair</h3>
<p>These methods come from Bio::SeqFeature::SimilarityPair</p> <h3>query</h3>
<pre> Title   : query
 Usage   : my $query = $hsp-&gt;query
 Function: Returns a SeqFeature representing the query in the HSP
 Returns : L&lt;Bio::SeqFeature::Similarity&gt;
 Args    : [optional] new value to set
</pre> <h3>hit</h3>
<pre> Title   : hit
 Usage   : my $hit = $hsp-&gt;hit
 Function: Returns a SeqFeature representing the hit in the HSP
 Returns : L&lt;Bio::SeqFeature::Similarity&gt;
 Args    : [optional] new value to set
</pre> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $evalue = $obj-&gt;significance();
           $obj-&gt;significance($evalue);
 Function: Get/Set the significance value
 Returns : numeric
 Args    : [optional] new value to set
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $hsp-&gt;strand('query')
 Function: Retrieves the strand for the HSP component requested
 Returns : +1 or -1
 Args    : 'hit' or 'subject' or 'sbjct' to retrieve the strand of the subject,
           'query' to retrieve the query strand (default)
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $score = $obj-&gt;score();
           $obj-&gt;score($value);
 Function: Get/Set the score value
 Returns : numeric
 Args    : [optional] new value to set
</pre> <h3>bits</h3>
<pre> Title   : bits
 Usage   : $bits = $obj-&gt;bits();
           $obj-&gt;bits($value);
 Function: Get/Set the bits value
 Returns : numeric
 Args    : [optional] new value to set
</pre> <h2>Private methods</h2> <h3>_calculate_seq_positions</h3>
<pre> Title   : _calculate_seq_positions
 Usage   : $self-&gt;_calculate_seq_positions
 Function: Internal function
 Returns :
 Args    :
</pre> <h3>n</h3>
<p>See documentation in <b>Bio::Search::HSP::HSPI::n()</b></p> <h3>range</h3>
<p>See documentation in <b>Bio::Search::HSP::HSPI::range()</b></p> <h3>links</h3>
<pre> Title   : links
 Usage   : $obj-&gt;links($newval)
 Function: Get/Set the Links value (from WU-BLAST)
           Indicates the placement of the alignment in the group of HSPs
 Returns : Value of links
 Args    : On set, new value (a scalar or undef, optional)
</pre> <h3>hsp_group</h3>
<pre> Title   : hsp_group
 Usage   : $obj-&gt;hsp_group($newval)
 Function: Get/Set the Group value (from WU-BLAST)
           Indicates a grouping of HSPs
 Returns : Value of group
 Args    : On set, new value (a scalar or undef, optional)
</pre> <h3>hit_features</h3>
<pre> Title   : hit_features
 Usage   : $obj-&gt;hit_features($newval)
 Function: Get/Set the HSP hit feature string (from some BLAST 2.2.13 text
           output), which is a string of overlapping or nearby features in HSP
           hit
 Returns : Value of hit features, if present
 Args    : On set, new value (a scalar or undef, optional)
</pre> <h2>Brief introduction on cigar string</h2>
<p>NOTE: the concept is originally from EnsEMBL docs at http://may2005.archive.ensembl.org/Docs/wiki/html/EnsemblDocs/CigarFormat.html Please append to these docs if you have a better definition.</p>
<p>Sequence alignment hits can be stored in a database as ungapped alignments. This imposes 2 major constraints on alignments:</p>
<p>a) alignments for a single hit record require multiple rows in the database, and b) it is not possible to accurately retrieve the exact original alignment.</p>
<p>Alternatively, sequence alignments can be stored as gapped alignments using the CIGAR line format (where CIGAR stands for Concise Idiosyncratic Gapped Alignment Report).</p>
<p>In the cigar line format alignments are stored as follows:</p>
<p>M: Match D: Deletion I: Insertion</p>
<p>An example of an alignment for a hypthetical protein match is shown below:</p>
<p>Query: 42 PGPAGLP----GSVGLQGPRGLRGPLP-GPLGPPL...</p>

<pre>            PG    P    G     GP   R      PLGP
</pre>
<p>Sbjct: 1672 PGTP*TPLVPLGPWVPLGPSSPR--LPSGPLGPTD...</p>
<p>protein_align_feature table as the following cigar line:</p>
<p>7M4D12M2I2MD7M</p> <h3>cigar_string</h3>
<pre>  Name:     cigar_string
  Usage:    $cigar_string = $hsp-&gt;cigar_string
  Function: Generate and return cigar string for this HSP alignment
  Args:     No input needed
  Return:   a cigar string
</pre> <h3>generate_cigar_string</h3>
<pre>  Name:     generate_cigar_string
  Usage:    my $cigar_string = Bio::Search::HSP::GenericHSP::generate_cigar_string ($qstr, $hstr);
  Function: generate cigar string from a simple sequence of alignment.
  Args:     the string of query and subject
  Return:   cigar string
</pre>
