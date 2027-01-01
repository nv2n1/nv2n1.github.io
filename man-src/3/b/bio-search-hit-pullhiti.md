---
title: "Bio::Search::Hit::PullHitI(3)"
name: "bio-search-hit-pullhiti"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-pullhiti/"
description: "Bio::Search::Hit::PullHitI – Bio::Search::Hit::HitI interface for pull parsers."
---

<p>Bio::Search::Hit::PullHitI – Bio::Search::Hit::HitI interface for pull parsers.</p> <h2>SYNOPSIS</h2>
<pre><code>        # This is an interface and cannot be instantiated
    # typically one gets HitI objects from a SearchIO stream via a ResultI
    use Bio::SearchIO;
    my $parser = Bio::SearchIO-&gt;new(-format =&gt; 'hmmer_pull',
                                   -file =&gt; 't/data/hmmpfam.out');
    my $result = $parser-&gt;next_result;
    my $hit    = $result-&gt;next_hit;
    $hit_name = $hit-&gt;name();
    $desc = $hit-&gt;description();
    $len = $hit-&gt;length
    $alg = $hit-&gt;algorithm();
    $score = $hit-&gt;raw_score();
    $significance = $hit-&gt;significance();
    $rank = $hit-&gt;rank(); # the Nth hit for a specific query
    while( $hsp = $obj-&gt;next_hsp()) { ... } # process in iterator fashion
    for my $hsp ( $obj-&gt;hsps()()) { ... } # process in list fashion</code></pre><h2>DESCRIPTION</h2>
<p>This object handles the hit data from a database sequence search.</p>
<p>PullHitI is for fast implementations that only do parsing work on the hit data when you actually request information by calling one of the HitI methods.</p>
<p>Many methods of HitI are implemented in a way suitable for inheriting classes that use Bio::PullParserI. It only really makes sense for PullHit modules to be created by (and have as a -parent) PullResult modules.</p>
<p>In addition to the usual -chunk and -parent, -hit_data is all you should supply when making a PullHit object. This will store that data and make it accessible via _raw_hit_data, which you can access in your subclass. It would be best to simply provide the data as the input -chunk instead, if the raw data is large enough.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006 Sendu Bala. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_setup</h3>
<pre> Title   : _setup
 Usage   : $self-&gt;_setup(@args)
 Function: Implementers should call this to setup common fields and deal with
           common arguments to new().
 Returns : n/a
 Args    : @args received in new().
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : $hit_name = $hit-&gt;name();
 Function: returns the name of the Hit sequence
 Returns : a scalar string
 Args    : none
</pre>
<p>The <b>name</b> of a hit is unique within a Result or within an Iteration.</p> <h3>description</h3>
<pre> Title   : description
 Usage   : $desc = $hit-&gt;description();
 Function: Retrieve the description for the hit
 Returns : a scalar string
 Args    : none
</pre> <h3>accession</h3>
<pre> Title   : accession
 Usage   : $acc = $hit-&gt;accession();
 Function: Retrieve the accession (if available) for the hit
 Returns : a scalar string (empty string if not set)
 Args    : none
</pre> <h3>locus</h3>
<pre> Title   : locus
 Usage   : $acc = $hit-&gt;locus();
 Function: Retrieve the locus(if available) for the hit
 Returns : a scalar string (empty string if not set)
 Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $len = $hit-&gt;length
 Function: Returns the length of the hit 
 Returns : integer
 Args    : none
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : $alg = $hit-&gt;algorithm();
 Function: Gets the algorithm specification that was used to obtain the hit
           For BLAST, the algorithm denotes what type of sequence was aligned 
           against what (BLASTN: dna-dna, BLASTP prt-prt, BLASTX translated 
           dna-prt, TBLASTN prt-translated dna, TBLASTX translated 
           dna-translated dna).
 Returns : a scalar string 
 Args    : none
</pre> <h3>raw_score</h3>
<pre> Title   : raw_score
 Usage   : $score = $hit-&gt;raw_score();
 Function: Gets the &quot;raw score&quot; generated by the algorithm.  What
           this score is exactly will vary from algorithm to algorithm,
           returning undef if unavailable.
 Returns : a scalar value
 Args    : none
</pre> <h3>score</h3>
<p>Equivalent to <b>raw_score()</b></p> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $significance = $hit-&gt;significance();
 Function: Used to obtain the E or P value of a hit, i.e. the probability that
           this particular hit was obtained purely by random chance.  If
           information is not available (nor calculatable from other
           information sources), return undef.
 Returns : a scalar value or undef if unavailable
 Args    : none
</pre> <h3>bits</h3>
<pre> Usage     : $hit_object-&gt;bits();
 Purpose   : Gets the bit score of the best HSP for the current hit.
 Example   : $bits = $hit_object-&gt;bits();
 Returns   : Integer or double for FASTA reports
 Argument  : n/a
 Comments  : For BLAST1, the non-bit score is listed in the summary line.
</pre>
<p>See Also : <b>score()</b></p> <h3>next_hsp</h3>
<pre> Title    : next_hsp
 Usage    : while( $hsp = $obj-&gt;next_hsp()) { ... }
 Function : Returns the next available High Scoring Pair
 Example  : 
 Returns  : L&lt;Bio::Search::HSP::HSPI&gt; object or null if finished
 Args     : none
</pre> <h3>hsps</h3>
<pre> Usage     : $hit_object-&gt;hsps();
 Purpose   : Get a list containing all HSP objects.
           : Get the numbers of HSPs for the current hit.
 Example   : @hsps = $hit_object-&gt;hsps();
           : $num  = $hit_object-&gt;hsps();  # alternatively, use num_hsps()
 Returns   : Array context : list of L&lt;Bio::Search::HSP::BlastHSP&gt; objects.
           : Scalar context: integer (number of HSPs).
           :                 (Equivalent to num_hsps()).
 Argument  : n/a. Relies on wantarray
 Throws    : Exception if the HSPs have not been collected.
</pre>
<p>See Also : <b>hsp()</b>, <b>num_hsps()</b></p> <h3>num_hsps</h3>
<pre> Usage     : $hit_object-&gt;num_hsps();
 Purpose   : Get the number of HSPs for the present Blast hit.
 Example   : $nhsps = $hit_object-&gt;num_hsps();
 Returns   : Integer
 Argument  : n/a
 Throws    : Exception if the HSPs have not been collected.
</pre>
<p>See Also : <b>hsps()</b></p> <h3>seq_inds</h3>
<pre> Usage     : $hit-&gt;seq_inds( seq_type, class, collapse );
 Purpose   : Get a list of residue positions (indices) across all HSPs
           : for identical or conserved residues in the query or sbjct sequence.
 Example   : @s_ind = $hit-&gt;seq_inds('query', 'identical');
           : @h_ind = $hit-&gt;seq_inds('hit', 'conserved');
           : @h_ind = $hit-&gt;seq_inds('hit', 'conserved', 1);
 Returns   : Array of integers 
           : May include ranges if collapse is non-zero.
 Argument  : [0] seq_type  = 'query' or 'hit' or 'sbjct'  (default = 'query')
           :                 ('sbjct' is synonymous with 'hit')
           : [1] class = 'identical' or 'conserved' or 'nomatch' or 'gap'
                   :         (default = 'identical')
           :         (can be shortened to 'id' or 'cons')
                   :         Note that 'conserved' includes identical unless you use
                   :         'conserved-not-identical'
           : [2] collapse = boolean, if non-zero, consecutive positions are
           :             merged using a range notation, e.g.,
           :             &quot;1 2 3 4 5 7 9 10 11&quot; collapses to &quot;1-5 7 9-11&quot;. This
           :             is useful for  consolidating long lists. Default = no
           :             collapse.
 Throws    : n/a.
</pre>
<p>See Also : <b>Bio::Search::HSP::HSPI::seq_inds()</b></p> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $hit-&gt;rewind;
 Function: Allow one to reset the HSP iterator to the beginning if possible
 Returns : none
 Args    : none
</pre> <h3>overlap</h3>
<pre> Usage     : $hit_object-&gt;overlap( [integer] );
 Purpose   : Gets/Sets the allowable amount overlap between different HSP
             sequences.
 Example   : $hit_object-&gt;overlap(5);
           : $overlap = $hit_object-&gt;overlap;
 Returns   : Integer.
 Argument  : integer.
 Throws    : n/a
 Status    : Deprecated
 Comments  : This value isn't used for anything
</pre> <h3>n</h3>
<pre> Usage     : $hit_object-&gt;n();
 Purpose   : Gets the N number for the current Blast hit.
           : This is the number of HSPs in the set which was ascribed
           : the lowest P-value (listed on the description line).
           : This number is not the same as the total number of HSPs.
           : To get the total number of HSPs, use num_hsps().
 Example   : $n = $hit_object-&gt;n();
 Returns   : Integer
 Argument  : n/a
 Throws    : Exception if HSPs have not been set (BLAST2 reports).
 Comments  : Note that the N parameter is not reported in gapped BLAST2.
           : Calling n() on such reports will result in a call to num_hsps().
           : The num_hsps() method will count the actual number of
           : HSPs in the alignment listing, which may exceed N in
           : some cases.
</pre>
<p>See Also : <b>num_hsps()</b></p> <h3>p</h3>
<pre> Usage     : $hit_object-&gt;p( [format] );
 Purpose   : Get the P-value for the best HSP of the given BLAST hit.
           : (Note that P-values are not provided with NCBI Blast2 reports).
 Example   : $p =  $sbjct-&gt;p;
           : $p =  $sbjct-&gt;p('exp');  # get exponent only.
           : ($num, $exp) =  $sbjct-&gt;p('parts'); # split sci notation into parts
 Returns   : Float or scientific notation number (the raw P-value, DEFAULT).
           : Integer if format == 'exp' (the magnitude of the base 10 exponent).
           : 2-element list (float, int) if format == 'parts' and P-value
           :                is in scientific notation (See Comments).
 Argument  : format: string of 'raw' | 'exp' | 'parts'
           :    'raw' returns value given in report. Default. (1.2e-34)
           :    'exp' returns exponent value only (34)
           :    'parts' returns the decimal and exponent as a 
           :            2-element list (1.2, -34) (See Comments).
 Throws    : Warns if no P-value is defined. Uses expect instead.
 Comments  : Using the 'parts' argument is not recommended since it will not
           : work as expected if the P-value is not in scientific notation.
           : That is, floats are not converted into sci notation before
           : splitting into parts.
</pre>
<p>See Also : <b>expect()</b>, <b>signif()</b>, <br/> <b>Bio::Search::BlastUtils::get_exponent()</b></p> <h3>hsp</h3>
<pre> Usage     : $hit_object-&gt;hsp( [string] );
 Purpose   : Get a single HSPI object for the present HitI object.
 Example   : $hspObj  = $hit_object-&gt;hsp;  # same as 'best'
           : $hspObj  = $hit_object-&gt;hsp('best');
           : $hspObj  = $hit_object-&gt;hsp('worst');
 Returns   : Object reference for a L&lt;Bio::Search::HSP::HSPI&gt; object.
 Argument  : String (or no argument).
           :   No argument (default) = highest scoring HSP (same as 'best').
           :   'best'  = highest scoring HSP.
           :   'worst' = lowest scoring HSP.
 Throws    : Exception if an unrecognized argument is used.
</pre>
<p>See Also : <b>hsps()</b>, num_hsps()</p> <h3>logical_length</h3>
<pre> Usage     : $hit_object-&gt;logical_length( [seq_type] );
           : (mostly intended for internal use).
 Purpose   : Get the logical length of the hit sequence.
           : If the Blast is a TBLASTN or TBLASTX, the returned length 
           : is the length of the would-be amino acid sequence (length/3).
           : For all other BLAST flavors, this function is the same as length().
 Example   : $len    = $hit_object-&gt;logical_length();
 Returns   : Integer 
 Argument  : seq_type = 'query' or 'hit' or 'sbjct' (default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  : This is important for functions like frac_aligned_query()
           : which need to operate in amino acid coordinate space when dealing
           : with [T]BLAST[NX] type reports.
</pre>
<p>See Also : <b>length()</b>, <b>frac_aligned_query()</b>, <br/> <b>frac_aligned_hit()</b></p> <h3>rank</h3>
<pre> Title   : rank
 Usage   : $obj-&gt;rank($newval)
 Function: Get/Set the rank of this Hit in the Query search list
           i.e. this is the Nth hit for a specific query
 Returns : value of rank
 Args    : newvalue (optional)
</pre> <h3>each_accession_number</h3>
<pre> Title   : each_accession_number
 Usage   : $obj-&gt;each_accession_number
 Function: Get each accession number listed in the description of the hit.
           If there are no alternatives, then only the primary accession will 
           be given (if there is one).
 Returns : list of all accession numbers in the description
 Args    : none
</pre> <h3>tiled_hsps</h3>
<pre> Usage     : $hit_object-&gt;tiled_hsps( [integer] );
 Purpose   : Gets/Sets an indicator for whether or not the HSPs in this Hit 
           : have been tiled.
 Example   : $hit_object-&gt;tiled_hsps(1);
           : if( $hit_object-&gt;tiled_hsps ) { # do something }
 Returns   : Boolean (1 or 0) 
 Argument  : integer (optional)
 Throws    : n/a
 Status    : Deprecated
 Notes     : This value is not used for anything
</pre> <h3>strand</h3>
<pre> Usage     : $sbjct-&gt;strand( [seq_type] );
 Purpose   : Gets the strand(s) for the query, sbjct, or both sequences
           : in the best HSP of the BlastHit object after HSP tiling.
           : Only valid for BLASTN, TBLASTX, BLASTX-query, TBLASTN-hit.
 Example   : $qstrand = $sbjct-&gt;strand('query');
           : $sstrand = $sbjct-&gt;strand('hit');
           : ($qstrand, $sstrand) = $sbjct-&gt;strand();
 Returns   : scalar context: integer '1', '-1', or '0'
           : array context without args: list of two strings (queryStrand, sbjctStrand)
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Argument  : In scalar context: seq_type = 'query' or 'hit' or 'sbjct' (default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
           : If you don't want the tiled data, iterate through each HSP
           : calling strand() on each (use hsps() to get all HSPs).
           :
           : Formerly (prior to 10/21/02), this method would return the
           : string &quot;-1/1&quot; for hits with HSPs on both strands.
           : However, now that strand and frame is properly being accounted
           : for during HSP tiling, it makes more sense for strand()
           : to return the strand data for the best HSP after tiling.
           :
           : If you really want to know about hits on opposite strands,
           : you should be iterating through the HSPs using methods on the
           : HSP objects.
           :
           : A possible use case where knowing whether a hit has HSPs 
           : on both strands would be when filtering via SearchIO for hits with 
           : this property. However, in this case it would be better to have a
           : dedicated method such as $hit-&gt;hsps_on_both_strands(). Similarly
           : for frame. This could be provided if there is interest.
</pre>
<p>See Also : Bio::Search::HSP::HSPI::strand()</p> <h3>frame</h3>
<pre> Usage     : $hit_object-&gt;frame();
 Purpose   : Gets the reading frame for the best HSP after HSP tiling.
           : This is only valid for BLASTX and TBLASTN/X type reports.
 Example   : $frame = $hit_object-&gt;frame();
 Returns   : Integer (-2 .. +2)
 Argument  : n/a
 Throws    : Exception if HSPs have not been set.
 Comments  : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
           : If you don't want the tiled data, iterate through each HSP
           : calling frame() on each (use hsps() to get all HSPs).
</pre>
<p>See Also : <b>hsps()</b></p> <h3>length_aln</h3>
<pre> Usage     : $hit_object-&gt;length_aln( [seq_type] );
 Purpose   : Get the total length of the aligned region for query or sbjct seq.
           : This number will include all HSPs, and excludes gaps.
 Example   : $len    = $hit_object-&gt;length_aln(); # default = query
           : $lenAln = $hit_object-&gt;length_aln('query');
 Returns   : Integer 
 Argument  : seq_Type = 'query' or 'hit' or 'sbjct' (Default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : Exception if the argument is not recognized.
 Comments  : This method will report the logical length of the alignment,
           : meaning that for TBLAST[NX] reports, the length is reported
           : using amino acid coordinate space (i.e., nucleotides / 3).
</pre>
<p>See Also : <b>length()</b>, <b>frac_aligned_query()</b>, <br/> <b>frac_aligned_hit()</b>, <b>gaps()</b>, <br/> <b>Bio::Search::SearchUtils::tile_hsps()</b>, <br/> <b>Bio::Search::HSP::BlastHSP::length()</b></p> <h3>gaps</h3>
<pre> Usage     : $hit_object-&gt;gaps( [seq_type] );
 Purpose   : Get the number of gaps in the aligned query, hit, or both sequences.
           : Data is summed across all HSPs.
 Example   : $qgaps = $hit_object-&gt;gaps('query');
           : $hgaps = $hit_object-&gt;gaps('hit');
           : $tgaps = $hit_object-&gt;gaps();    # default = total (query + hit)
 Returns   : scalar context: integer
           : array context without args: two-element list of integers  
           :    (queryGaps, hitGaps)
           : Array context can be forced by providing an argument of 'list' or
                   : 'array'.
           :
           : CAUTION: Calling this method within printf or sprintf is arrray
                   : context.
           : So this function may not give you what you expect. For example:
           :          printf &quot;Total gaps: %d&quot;, $hit-&gt;gaps();
           : Actually returns a two-element array, so what gets printed 
           : is the number of gaps in the query, not the total
           :
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total' | 'list'
           : (default = 'total') ('sbjct' is synonymous with 'hit')
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through each HSP object.
</pre> <h3>matches</h3>
<pre> Usage     : $hit_object-&gt;matches( [class] );
 Purpose   : Get the total number of identical or conserved matches 
           : (or both) across all HSPs.
           : (Note: 'conservative' matches are indicated as 'positives' 
           :         in BLAST reports.)
 Example   : ($id,$cons) = $hit_object-&gt;matches(); # no argument
           : $id = $hit_object-&gt;matches('id');
           : $cons = $hit_object-&gt;matches('cons'); 
 Returns   : Integer or a 2-element array of integers 
 Argument  : [0] class = 'id' | 'cons' OR none.
           : [1] seq_type  = 'query' or 'hit' or 'sbjct'  (default = 'query')
           :                 ('sbjct' is synonymous with 'hit')
           : If no argument is provided, both identical and conservative 
           : numbers are returned in a two element list.
           : (Other terms can be used to refer to the conservative
           :  matches, e.g., 'positive'. All that is checked is whether or
           :  not the supplied string starts with 'id'. If not, the 
           : conservative matches are returned.)
</pre> <h3>start</h3>
<pre> Usage     : $sbjct-&gt;start( [seq_type] );
 Purpose   : Gets the start coordinate for the query, sbjct, or both sequences
           : in the object. If there is more than one HSP, the lowest start
           : value of all HSPs is returned.
 Example   : $qbeg = $sbjct-&gt;start('query');
           : $sbeg = $sbjct-&gt;start('hit');
           : ($qbeg, $sbeg) = $sbjct-&gt;start();
 Returns   : scalar context: integer 
           : array context without args: list of two integers (queryStart,
           : sbjctStart)
           : Array context can be &quot;induced&quot; by providing an argument of 'list'
           : or 'array'.
 Argument  : 'query' or 'hit' or 'sbjct' (default = 'query') ('sbjct' is
             synonymous with 'hit')
</pre> <h3>end</h3>
<pre> Usage     : $sbjct-&gt;end( [seq_type] );
 Purpose   : Gets the end coordinate for the query, sbjct, or both sequences
           : in the object. If there is more than one HSP, the largest end
           : value of all HSPs is returned.
 Example   : $qend = $sbjct-&gt;end('query');
           : $send = $sbjct-&gt;end('hit');
           : ($qend, $send) = $sbjct-&gt;end();
 Returns   : scalar context: integer
           : array context without args: list of two integers 
           : (queryEnd, sbjctEnd)
           : Array context can be &quot;induced&quot; by providing an argument 
           : of 'list' or 'array'.
 Argument  : 'query' or 'hit' or 'sbjct' (default = 'query') ('sbjct' is
             synonymous with 'hit')
</pre> <h3>range</h3>
<pre> Usage     : $sbjct-&gt;range( [seq_type] );
 Purpose   : Gets the (start, end) coordinates for the query or sbjct sequence
           : in the HSP alignment.
 Example   : ($qbeg, $qend) = $sbjct-&gt;range('query');
           : ($sbeg, $send) = $sbjct-&gt;range('hit');
 Returns   : Two-element array of integers 
 Argument  : seq_type = string, 'query' or 'hit' or 'sbjct'  (default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
</pre>
<p>See Also : <b>start()</b>, <b>end()</b></p> <h3>frac_identical</h3>
<pre> Usage     : $hit_object-&gt;frac_identical( [seq_type] );
 Purpose   : Get the overall fraction of identical positions across all HSPs.
           : The number refers to only the aligned regions and does not
           : account for unaligned regions in between the HSPs, if any.
 Example   : $frac_iden = $hit_object-&gt;frac_identical('query');
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total'
           : default = 'query' (but see comments below).
           : ('sbjct' is synonymous with 'hit')
</pre> <h3>frac_conserved</h3>
<pre> Usage     : $hit_object-&gt;frac_conserved( [seq_type] );
 Purpose   : Get the overall fraction of conserved positions across all HSPs.
           : The number refers to only the aligned regions and does not
           : account for unaligned regions in between the HSPs, if any.
 Example   : $frac_cons = $hit_object-&gt;frac_conserved('hit');
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total'
           : default = 'query' (but see comments below).
           : ('sbjct' is synonymous with 'hit')
</pre> <h3>frac_aligned_query</h3>
<pre> Usage     : $hit_object-&gt;frac_aligned_query();
 Purpose   : Get the fraction of the query sequence which has been aligned
           : across all HSPs (not including intervals between non-overlapping
           : HSPs).
 Example   : $frac_alnq = $hit_object-&gt;frac_aligned_query();
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : none
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
</pre> <h3>frac_aligned_hit</h3>
<pre> Usage     : $hit_object-&gt;frac_aligned_hit();
 Purpose   : Get the fraction of the hit (sbjct) sequence which has been aligned
           : across all HSPs (not including intervals between non-overlapping
           : HSPs).
 Example   : $frac_alnq = $hit_object-&gt;frac_aligned_hit();
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : none
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
</pre> <h3>num_unaligned_hit</h3>
<pre> Usage     : $hit_object-&gt;num_unaligned_hit();
 Purpose   : Get the number of the unaligned residues in the hit sequence.
           : Sums across all all HSPs.
 Example   : $num_unaln = $hit_object-&gt;num_unaligned_hit();
 Returns   : Integer
 Argument  : none
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
</pre> <h3>num_unaligned_query</h3>
<pre> Usage     : $hit_object-&gt;num_unaligned_query();
 Purpose   : Get the number of the unaligned residues in the query sequence.
           : Sums across all all HSPs.
 Example   : $num_unaln = $hit_object-&gt;num_unaligned_query();
 Returns   : Integer
 Argument  : none
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
</pre>
