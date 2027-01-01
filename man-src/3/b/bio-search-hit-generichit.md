---
title: "Bio::Search::Hit::GenericHit(3)"
name: "bio-search-hit-generichit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-generichit/"
description: "Bio::Search::Hit::GenericHit – A generic implementation of the Bio::Search::Hit::HitI interface"
---

<p>Bio::Search::Hit::GenericHit – A generic implementation of the Bio::Search::Hit::HitI interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Hit::GenericHit;
    my $hit = Bio::Search::Hit::GenericHit-&gt;new(-algorithm =&gt; 'blastp');
    # typically one gets HitI objects from a SearchIO stream via a ResultI
    use Bio::SearchIO;
    my $parser = Bio::SearchIO-&gt;new(-format =&gt; 'blast', -file =&gt; 'result.bls');
    my $result = $parser-&gt;next_result;
    my $hit    = $result-&gt;next_hit;</code></pre><p># TODO: Describe how to configure a SearchIO stream so that it generates # GenericHit objects.</p><h2>DESCRIPTION</h2>
<p>This object handles the hit data from a Database Sequence Search such as FASTA or BLAST.</p>
<p>Unless you're writing a parser, you won't ever need to create a GenericHit or any other HitI-implementing object. If you use the SearchIO system, HitI objects are created automatically from a SearchIO stream which returns Bio::Search::Hit::HitI objects.</p>
<p>For documentation on what you can do with GenericHit (and other HitI objects), please see the API documentation in Bio::Search::Hit::HitI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org Email sac-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Hit::GenericHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::GenericHit object 
 Returns : Bio::Search::Hit::GenericHit
 Args    : -name         =&gt; Name of Hit (required)
           -description  =&gt; Description (optional)
           -accession    =&gt; Accession number (optional)
           -ncbi_gi      =&gt; NCBI GI UID (optional)
           -length       =&gt; Length of the Hit (optional)
           -score        =&gt; Raw Score for the Hit (optional)
           -bits         =&gt; Bit Score for the Hit (optional)
           -significance =&gt; Significance value for the Hit (optional)
           -algorithm    =&gt; Algorithm used (BLASTP, FASTX, etc...)
           -hsps         =&gt; Array ref of HSPs for this Hit. 
           -found_again  =&gt; boolean, true if hit appears in a 
                            &quot;previously found&quot; section of a PSI-Blast report.
           -hsp_factory  =&gt; Bio::Factory::ObjectFactoryI able to create HSPI
                            objects.
</pre> <h3>add_hsp</h3>
<pre> Title   : add_hsp
 Usage   : $hit-&gt;add_hsp($hsp)
 Function: Add a HSP to the collection of HSPs for a Hit
 Returns : number of HSPs in the Hit
 Args    : Bio::Search::HSP::HSPI object, OR hash ref containing data suitable
           for creating a HSPI object (&amp;hsp_factory must be set to get it back)
</pre> <h3>hsp_factory</h3>
<pre> Title   : hsp_factory
 Usage   : $hit-&gt;hsp_factory($hsp_factory)
 Function: Get/set the factory used to build HSPI objects if necessary.
 Returns : Bio::Factory::ObjectFactoryI
 Args    : Bio::Factory::ObjectFactoryI
</pre> <h3>Bio::Search::Hit::HitI methods</h3>
<p>Implementation of Bio::Search::Hit::HitI methods</p> <h3>name</h3>
<pre> Title   : name
 Usage   : $hit_name = $hit-&gt;name();
 Function: returns the name of the Hit sequence
 Returns : a scalar string
 Args    : [optional] scalar string to set the name
</pre> <h3>accession</h3>
<pre> Title   : accession
 Usage   : $acc = $hit-&gt;accession();
 Function: Retrieve the accession (if available) for the hit
 Returns : a scalar string (empty string if not set)
 Args    : none
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $desc = $hit-&gt;description();
 Function: Retrieve the description for the hit
 Returns : a scalar string
 Args    : [optional] scalar string to set the description
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $len = $hit-&gt;length
 Function: Returns the length of the hit 
 Returns : integer
 Args    : [optional] integer to set the length
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : $alg = $hit-&gt;algorithm();
 Function: Gets the algorithm specification that was used to obtain the hit
           For BLAST, the algorithm denotes what type of sequence was aligned 
           against what (BLASTN: dna-dna, BLASTP prt-prt, BLASTX translated 
           dna-prt, TBLASTN prt-translated dna, TBLASTX translated 
           dna-translated dna).
 Returns : a scalar string 
 Args    : [optional] scalar string to set the algorithm
</pre> <h3>raw_score</h3>
<pre> Title   : raw_score
 Usage   : $score = $hit-&gt;raw_score();
 Function: Gets the &quot;raw score&quot; generated by the algorithm.  What
           this score is exactly will vary from algorithm to algorithm,
           returning undef if unavailable.
 Returns : a scalar value
 Args    : [optional] scalar value to set the raw score
</pre> <h3>score</h3>
<p>Equivalent to <b>raw_score()</b></p> <h3>significance</h3>
<pre> Title   : significance
 Usage   : $significance = $hit-&gt;significance();
 Function: Used to obtain the E or P value of a hit, i.e. the probability that
           this particular hit was obtained purely by random chance.  If
           information is not available (nor calculatable from other
           information sources), return undef.
 Returns : a scalar value or undef if unavailable
 Args    : [optional] scalar value to set the significance
</pre> <h3>bits</h3>
<pre> Usage     : $hit_object-&gt;bits();
 Purpose   : Gets the bit score of the best HSP for the current hit.
 Example   : $bits = $hit_object-&gt;bits();
 Returns   : Integer or undef if bit score is not set
 Argument  : n/a
 Comments  : For BLAST1, the non-bit score is listed in the summary line.
</pre>
<p>See Also : <b>score()</b></p> <h3>next_hsp</h3>
<pre> Title    : next_hsp
 Usage    : while( $hsp = $obj-&gt;next_hsp()) { ... }
 Function : Returns the next available High Scoring Pair
 Example  : 
 Returns  : Bio::Search::HSP::HSPI object or null if finished
 Args     : none
</pre> <h3>hsps</h3>
<pre> Usage     : $hit_object-&gt;hsps();
 Purpose   : Get a list containing all HSP objects.
           : Get the numbers of HSPs for the current hit.
 Example   : @hsps = $hit_object-&gt;hsps();
           : $num  = $hit_object-&gt;hsps();  # alternatively, use num_hsps()
 Returns   : Array context : list of Bio::Search::HSP::BlastHSP.pm objects.
           : Scalar context: integer (number of HSPs).
           :                 (Equivalent to num_hsps()).
 Argument  : n/a. Relies on wantarray
 Throws    : Exception if the HSPs have not been collected.
</pre>
<p>See Also : <b>hsp()</b>, <b>num_hsps()</b></p> <h3>num_hsps</h3>
<pre> Usage     : $hit_object-&gt;num_hsps();
 Purpose   : Get the number of HSPs for the present hit.
 Example   : $nhsps = $hit_object-&gt;num_hsps();
 Returns   : Integer or '-' if HSPs have not been callected
 Argument  : n/a
</pre>
<p>See Also : <b>hsps()</b></p> <h3>rewind</h3>
<pre> Title   : rewind
 Usage   : $hit-&gt;rewind;
 Function: Allow one to reset the HSP iterator to the beginning
           Since this is an in-memory implementation
 Returns : none
 Args    : none
</pre> <h3>ambiguous_aln</h3>
<pre> Usage     : $ambig_code = $hit_object-&gt;ambiguous_aln();
 Purpose   : Sets/Gets ambiguity code data member.
 Example   : (see usage)
 Returns   : String = 'q', 's', 'qs', '-'
           :   'q'  = query sequence contains overlapping sub-sequences 
           :          while sbjct does not.
           :   's'  = sbjct sequence contains overlapping sub-sequences 
           :          while query does not.
           :   'qs' = query and sbjct sequence contains overlapping sub-sequences
           :          relative to each other.
           :   '-'  = query and sbjct sequence do not contains multiple domains 
           :          relative to each other OR both contain the same distribution
           :          of similar domains.
 Argument  : n/a
 Throws    : n/a
 Comment   : Note: &quot;sbjct&quot; is synonymous with &quot;hit&quot;
</pre> <h3>overlap</h3>
<p>See documentation in <b>Bio::Search::Hit::HitI::overlap()</b></p> <h3>n</h3>
<pre> Usage     : $hit_object-&gt;n();
 Purpose   : Gets the N number for the current hit.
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
           : ($num, $exp) =  $sbjct-&gt;p('parts');  # split sci notation into parts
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
<p>See Also : <b>expect()</b>, <b>significance()</b>, <b>Bio::Search::SearchUtils::get_exponent()</b></p> <h3>hsp</h3>
<pre> Usage     : $hit_object-&gt;hsp( [string] );
 Purpose   : Get a single HSPI object for the present HitI object.
 Example   : $hspObj  = $hit_object-&gt;hsp;  # same as 'best'
           : $hspObj  = $hit_object-&gt;hsp('best');
           : $hspObj  = $hit_object-&gt;hsp('worst');
 Returns   : Object reference for a Bio::Search::HSP::BlastHSP.pm object.
 Argument  : String (or no argument).
           :   No argument (default) = highest scoring HSP (same as 'best').
           :   'best' or 'first' = highest scoring HSP.
           :   'worst' or 'last' = lowest scoring HSP.
 Throws    : Exception if the HSPs have not been collected.
           : Exception if an unrecognized argument is used.
</pre>
<p>See Also : <b>hsps()</b>, num_hsps()</p> <h3>logical_length</h3>
<pre> Usage     : $hit_object-&gt;logical_length( [seq_type] );
           : (mostly intended for internal use).
 Purpose   : Get the logical length of the hit sequence.
           : This is necessary since the number of identical/conserved residues 
           : can be in terms of peptide sequence space, yet the query and/or hit
           : sequence are in nucleotide space.
 Example   : $len    = $hit_object-&gt;logical_length();
 Returns   : Integer 
 Argument  : seq_type = 'query' or 'hit' or 'sbjct' (default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  :
           : In the case of BLAST flavors:
           : For TBLASTN reports, the length of the aligned portion of the 
           : nucleotide hit sequence is divided by 3; for BLASTX reports, 
           : the length of the aligned portion of the nucleotide query 
           : sequence is divided by 3. For TBLASTX reports, the length of 
           : both hit and query sequence are converted.
           :
           : This is important for functions like frac_aligned_query()
           : which need to operate in amino acid coordinate space when dealing
           : with [T]BLAST[NX] type reports.
</pre>
<p>See Also : <b>length()</b>, <b>frac_aligned_query()</b>, <b>frac_aligned_hit()</b></p> <h3>length_aln</h3>
<pre> Usage     : $hit_object-&gt;length_aln( [seq_type] );
 Purpose   : Get the total length of the aligned region for query or sbjct seq.
           : This number will include all HSPs
 Example   : $len    = $hit_object-&gt;length_aln(); # default = query
           : $lenAln = $hit_object-&gt;length_aln('query');
 Returns   : Integer 
 Argument  : seq_Type = 'query' or 'hit' or 'sbjct' (Default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : Exception if the argument is not recognized.
 Comments  : This method will report the logical length of the alignment,
           : meaning that for TBLAST[NX] reports, the length is reported
           : using amino acid coordinate space (i.e., nucleotides / 3).
           : 
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
           : If you don't want the tiled data, iterate through each HSP
           : calling length() on each (use hsps() to get all HSPs).
</pre>
<p>See Also : <b>length()</b>, <b>frac_aligned_query()</b>, <b>frac_aligned_hit()</b>, <b>gaps()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b>, <b>Bio::Search::HSP::BlastHSP::length()</b></p> <h3>gaps</h3>
<pre> Usage     : $hit_object-&gt;gaps( [seq_type] );
 Purpose   : Get the number of gaps in the aligned query, hit, or both sequences.
           : Data is summed across all HSPs.
 Example   : $qgaps = $hit_object-&gt;gaps('query');
           : $hgaps = $hit_object-&gt;gaps('hit');
           : $tgaps = $hit_object-&gt;gaps();    # default = total (query + hit)
 Returns   : scalar context: integer
           : array context without args: two-element list of integers  
           :    (queryGaps, hitGaps)
           : Array context can be forced by providing an argument of 'list' or 'array'.
           :
           : CAUTION: Calling this method within printf or sprintf is arrray context.
           : So this function may not give you what you expect. For example:
           :          printf &quot;Total gaps: %d&quot;, $hit-&gt;gaps();
           : Actually returns a two-element array, so what gets printed 
           : is the number of gaps in the query, not the total
           :
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total' | 'list'  (default = 'total')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through each HSP object.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
           : Not relying on wantarray since that will fail in situations 
           : such as printf &quot;%d&quot;, $hit-&gt;gaps() in which you might expect to 
           : be printing the total gaps, but evaluates to array context.
</pre>
<p>See Also : <b>length_aln()</b></p> <h3>matches</h3>
<p>See documentation in <b>Bio::Search::Hit::HitI::matches()</b></p> <h3>start</h3>
<pre> Usage     : $sbjct-&gt;start( [seq_type] );
 Purpose   : Gets the start coordinate for the query, sbjct, or both sequences
           : in the BlastHit object. If there is more than one HSP, the lowest start
           : value of all HSPs is returned.
 Example   : $qbeg = $sbjct-&gt;start('query');
           : $sbeg = $sbjct-&gt;start('hit');
           : ($qbeg, $sbeg) = $sbjct-&gt;start();
 Returns   : scalar context: integer 
           : array context without args: list of two integers (queryStart, sbjctStart)
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Argument  : In scalar context: seq_type = 'query' or 'hit' or 'sbjct' (default = 'query')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
</pre>
<p>See Also : <b>end()</b>, <b>range()</b>, <b>strand()</b>, <br/> Bio::Search::HSP::BlastHSP::start</p> <h3>end</h3>
<pre> Usage     : $sbjct-&gt;end( [seq_type] );
 Purpose   : Gets the end coordinate for the query, sbjct, or both sequences
           : in the BlastHit object. If there is more than one HSP, 
             the largest end
           : value of all HSPs is returned.
 Example   : $qend = $sbjct-&gt;end('query');
           : $send = $sbjct-&gt;end('hit');
           : ($qend, $send) = $sbjct-&gt;end();
 Returns   : scalar context: integer
           : array context without args: list of two integers 
           : (queryEnd, sbjctEnd)
           : Array context can be &quot;induced&quot; by providing an argument 
           : of 'list' or 'array'.
 Argument  : In scalar context: seq_type = 'query' or 'sbjct'
           :  (case insensitive). If not supplied, 'query' is used.
 Throws    : n/a
</pre>
<p>See Also : <b>start()</b>, <b>range()</b>, <b>strand()</b></p> <h3>range</h3>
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
 Throws    : n/a
 Comments  :
           : To compute the fraction identical, the logical length of the 
           : aligned portion of the sequence is used, meaning that
           : in the case of BLAST flavors, for TBLASTN reports, the length of 
           : the aligned portion of the 
           : nucleotide hit sequence is divided by 3; for BLASTX reports, 
           : the length of the aligned portion of the nucleotide query 
           : sequence is divided by 3. For TBLASTX reports, the length of 
           : both hit and query sequence are converted.
           : This is necessary since the number of identical residues is
           : in terms of peptide sequence space.
           :
           : Different versions of Blast report different values for the total
           : length of the alignment. This is the number reported in the
           : denominators in the stats section:
           : &quot;Identical = 34/120 Positives = 67/120&quot;.
           : NCBI BLAST uses the total length of the alignment (with gaps)
           : WU-BLAST uses the length of the query sequence (without gaps).
           :
           : Therefore, when called with an argument of 'total',
           : this method will report different values depending on the
           : version of BLAST used. Total does NOT take into account HSP
           : tiling, so it should not be used.
           :
           : To get the fraction identical among only the aligned residues,
           : ignoring the gaps, call this method without an argument or 
           : with an argument of 'query' or 'hit'.
           :
           : If you need data for each HSP, use hsps() and then iterate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically.
</pre>
<p>See Also : <b>frac_conserved()</b>, <b>frac_aligned_query()</b>, <b>matches()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>frac_conserved</h3>
<pre> Usage     : $hit_object-&gt;frac_conserved( [seq_type] );
 Purpose   : Get the overall fraction of conserved positions across all HSPs.
           : The number refers to only the aligned regions and does not
           : account for unaligned regions in between the HSPs, if any.
 Example   : $frac_cons = $hit_object-&gt;frac_conserved('hit');
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total'
           : default = 'query' (but see comments below).
           : ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  :
           : To compute the fraction conserved, the logical length of the 
           : aligned portion of the sequence is used, meaning that
           : in the case of BLAST flavors, for TBLASTN reports, the length of 
           : the aligned portion of the 
           : nucleotide hit sequence is divided by 3; for BLASTX reports, 
           : the length of the aligned portion of the nucleotide query 
           : sequence is divided by 3. For TBLASTX reports, the length of 
           : both hit and query sequence are converted.
           : This is necessary since the number of conserved residues is
           : in terms of peptide sequence space.
           :
           : Different versions of Blast report different values for the total
           : length of the alignment. This is the number reported in the
           : denominators in the stats section:
           : &quot;Positives = 34/120 Positives = 67/120&quot;.
           : NCBI BLAST uses the total length of the alignment (with gaps)
           : WU-BLAST uses the length of the query sequence (without gaps).
           :
           : Therefore, when called with an argument of 'total',
           : this method will report different values depending on the
           : version of BLAST used. Total does NOT take into account HSP
           : tiling, so it should not be used.
           :
           : To get the fraction conserved among only the aligned residues,
           : ignoring the gaps, call this method without an argument or 
           : with an argument of 'query' or 'hit'.
           :
           : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically.
</pre>
<p>See Also : <b>frac_identical()</b>, <b>matches()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>frac_aligned_query</h3>
<pre> Usage     : $hit_object-&gt;frac_aligned_query();
 Purpose   : Get the fraction of the query sequence which has been aligned
           : across all HSPs (not including intervals between non-overlapping
           : HSPs).
 Example   : $frac_alnq = $hit_object-&gt;frac_aligned_query();
 Returns   : Float (2-decimal precision, e.g., 0.75),
           : or undef if query length is unknown to avoid division by 0.
 Argument  : n/a
 Throws    : n/a
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically.
</pre>
<p>See Also : <b>frac_aligned_hit()</b>, <b>logical_length()</b>, <b>length_aln()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>frac_aligned_hit</h3>
<pre> Usage     : $hit_object-&gt;frac_aligned_hit();
 Purpose   : Get the fraction of the hit (sbjct) sequence which has been aligned
           : across all HSPs (not including intervals between non-overlapping
           : HSPs).
 Example   : $frac_alnq = $hit_object-&gt;frac_aligned_hit();
 Returns   : Float (2-decimal precision, e.g., 0.75),
           : or undef if hit length is unknown to avoid division by 0.
 Argument  : n/a
 Throws    : n/a
 Comments  : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically.
</pre>
<p>See Also : <b>frac_aligned_query()</b>, <b>matches()</b>, , <b>logical_length()</b>, <b>length_aln()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>frac_aligned_sbjct</h3>
<p>Same as <b>frac_aligned_hit()</b></p> <h3>num_unaligned_sbjct</h3>
<p>Same as <b>num_unaligned_hit()</b></p> <h3>num_unaligned_hit</h3>
<pre> Usage     : $hit_object-&gt;num_unaligned_hit();
 Purpose   : Get the number of the unaligned residues in the hit sequence.
           : Sums across all all HSPs.
 Example   : $num_unaln = $hit_object-&gt;num_unaligned_hit();
 Returns   : Integer
 Argument  : n/a
 Throws    : n/a
 Comments  : See notes regarding logical lengths in the comments for frac_aligned_hit().
           : They apply here as well.
           : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
</pre>
<p>See Also : <b>num_unaligned_query()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b>, <b>frac_aligned_hit()</b></p> <h3>num_unaligned_query</h3>
<pre> Usage     : $hit_object-&gt;num_unaligned_query();
 Purpose   : Get the number of the unaligned residues in the query sequence.
           : Sums across all all HSPs.
 Example   : $num_unaln = $hit_object-&gt;num_unaligned_query();
 Returns   : Integer
 Argument  : n/a
 Throws    : n/a
 Comments  : See notes regarding logical lengths in the comments for frac_aligned_query().
           : They apply here as well.
           : If you need data for each HSP, use hsps() and then interate
           : through the HSP objects.
           : This method requires that all HSPs be tiled. If they have not
           : already been tiled, they will be tiled first automatically..
</pre>
<p>See Also : <b>num_unaligned_hit()</b>, <b>frac_aligned_query()</b>, <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>seq_inds</h3>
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
           : [1] class     = 'identical' or 'conserved' (default = 'identical')
           :              (can be shortened to 'id' or 'cons')
           :              (actually, anything not 'id' will evaluate to 'conserved').
           : [2] collapse  = boolean, if non-zero, consecutive positions are merged
           :             using a range notation, e.g., &quot;1 2 3 4 5 7 9 10 11&quot; 
           :             collapses to &quot;1-5 7 9-11&quot;. This is useful for 
           :             consolidating long lists. Default = no collapse.
 Throws    : n/a.
</pre>
<p>See Also : <b>Bio::Search::HSP::BlastHSP::seq_inds()</b></p> <h3>strand</h3>
<p>See documentation in <b>Bio::Search::Hit::HitI::strand()</b></p> <h3>frame</h3>
<p>See documentation in <b>Bio::Search::Hit::HitI::frame()</b></p> <h3>rank</h3>
<pre> Title   : rank
 Usage   : $obj-&gt;rank($newval)
 Function: Get/Set the rank of this Hit in the Query search list
           i.e. this is the Nth hit for a specific query
 Returns : value of rank
 Args    : newvalue (optional)
</pre> <h3>locus</h3>
<pre> Title   : locus
 Usage   : $locus = $hit-&gt;locus();
 Function: Retrieve the locus (if available) for the hit
 Returns : a scalar string (empty string if not set)
 Args    : none
</pre> <h3>each_accession_number</h3>
<pre> Title   : each_accession_number
 Usage   : @each_accession_number = $hit-&gt;each_accession_number();
 Function: Get each accession number listed in the description of the hit.
           If there are no alternatives, then only the primary accession will 
           be given
 Returns : list of all accession numbers in the description
 Args    : none
</pre> <h3>tiled_hsps</h3>
<p>See documentation in <b>Bio::Search::SearchUtils::tile_hsps()</b></p> <h3>query_length</h3>
<pre> Title   : query_length
 Usage   : $obj-&gt;query_length($newval)
 Function: Get/Set the query_length
 Returns : value of query_length (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>ncbi_gi</h3>
<pre> Title   : ncbi_gi
 Usage   : $acc = $hit-&gt;ncbi_gi();
 Function: Retrieve the NCBI Unique ID (aka the GI #),
           if available, for the hit
 Returns : a scalar string (empty string if not set)
 Args    : none
 Note    : As of Sept. 2016 NCBI records will no longer have a
           GI; this attributue will remain in place for older
           records
</pre> <h3>sort_hits</h3>
<pre> Title          : sort_hsps
 Usage          : $result-&gt;sort_hsps(\&amp;sort_function)
 Function       : Sorts the available HSP objects by a user-supplied function. Defaults to sort
                  by descending score.
 Returns        : n/a
 Args           : A coderef for the sort function.  See the documentation on the Perl sort()
                  function for guidelines on writing sort functions.  
 Note           : To access the special variables $a and $b used by the Perl sort() function 
                  the user function must access Bio::Search::Hit::HitI namespace. 
                  For example, use :
                  $hit-&gt;sort_hsps( sub{$Bio::Search::Result::HitI::a-&gt;length &lt;=&gt; 
                                          $Bio::Search::Result::HitI::b-&gt;length});
                   NOT $hit-&gt;sort_hsps($a-&gt;length &lt;=&gt; $b-&gt;length);
</pre> <h3>iteration</h3>
<pre> Usage     : $hit-&gt;iteration( $iteration_num );
 Purpose   : Gets the iteration number in which the Hit was found.
 Example   : $iteration_num = $sbjct-&gt;iteration();
 Returns   : Integer greater than or equal to 1
             Non-PSI-BLAST reports may report iteration as 1, but this number
             is only meaningful for PSI-BLAST reports.
 Argument  : iteration_num (optional, used when setting only)
 Throws    : none
</pre>
<p>See Also : <b>found_again()</b></p> <h3>found_again</h3>
<pre> Title     : found_again
 Usage     : $hit-&gt;found_again;
             $hit-&gt;found_again(1);
 Purpose   : Gets a boolean indicator whether or not the hit has
             been found in a previous iteration.
             This is only applicable to PSI-BLAST reports.
              This method indicates if the hit was reported in the 
              &quot;Sequences used in model and found again&quot; section of the
              PSI-BLAST report or if it was reported in the
              &quot;Sequences not found previously or not previously below threshold&quot;
              section of the PSI-BLAST report. Only for hits in iteration &gt; 1.
 Example   : if( $hit-&gt;found_again()) { ... };
 Returns   : Boolean, true (1) if the hit has been found in a 
             previous PSI-BLAST iteration.
             Returns false (0 or undef) for hits that have not occurred in a
             previous PSI-BLAST iteration.
 Argument  : Boolean (1 or 0). Only used for setting.
 Throws    : none
</pre>
<p>See Also : <b>iteration()</b></p>
