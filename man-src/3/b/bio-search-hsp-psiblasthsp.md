---
title: "Bio::Search::HSP::PsiBlastHSP(3)"
name: "bio-search-hsp-psiblasthsp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hsp-psiblasthsp/"
description: "Bio::Search::HSP::PsiBlastHSP – Bioperl BLAST High-Scoring Pair object"
---

<p>Bio::Search::HSP::PsiBlastHSP – Bioperl BLAST High-Scoring Pair object</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::Search::Hit::BlastHit.</code></pre><h2>DESCRIPTION</h2>
<p>A Bio::Search::HSP::PsiBlastHSP object provides an interface to data obtained in a single alignment section of a Blast report (known as a &quot;High-scoring Segment Pair&quot;). This is essentially a pairwise alignment with score information.</p>
<p>PsiBlastHSP objects are accessed via Bio::Search::Hit::BlastHit objects after parsing a BLAST report using the Bio::SearchIO system.</p>
<p>The construction of PsiBlastHSP objects is performed by Bio::Factory::BlastHitFactory in a process that is orchestrated by the Blast parser (Bio::SearchIO::psiblast). The resulting PsiBlastHSPs are then accessed via Bio::Search::Hit::BlastHit). Therefore, you do not need to use Bio::Search::HSP::PsiBlastHSP) directly. If you need to construct PsiBlastHSPs directly, see the <b>new()</b> function for details.</p>
<p>For Bio::SearchIO BLAST parsing usage examples, see the &quot;examples/search-blast&quot; directory of the Bioperl distribution.</p> <h3>Start and End coordinates</h3>
<p>Sequence endpoints are swapped so that start is always less than end. This affects For TBLASTN/X hits on the minus strand. Strand information can be recovered using the <b>strand()</b> method. This normalization step is standard Bioperl practice. It also facilitates use of range information by methods such as <b>match()</b>.</p>
<dl> 
<dt>•</dt> 
<dd>Supports BLAST versions 1.x and 2.x, gapped and ungapped.</dd>
</dl>
<p>Bio::Search::HSP::PsiBlastHSP.pm has the ability to extract a list of all residue indices for identical and conservative matches along both query and sbjct sequences. Since this degree of detail is not always needed, this behavior does not occur during construction of the PsiBlastHSP object. These data will automatically be collected as necessary as the PsiBlastHSP.pm object is used.</p> <h2>DEPENDENCIES</h2>
<p>Bio::Search::HSP::PsiBlastHSP.pm is a concrete class that inherits from Bio::SeqFeature::SimilarityPair and Bio::Search::HSP::HSPI. Bio::Seq and Bio::SimpleAlign are employed for creating sequence and alignment objects, respectively.</p> <h3>Relationship to Bio::SimpleAlign and Bio::Seq</h3>
<p>PsiBlastHSP.pm can provide the query or sbjct sequence as a Bio::Seq object via the <b>seq()</b> method. The PsiBlastHSP.pm object can also create a two-sequence Bio::SimpleAlign alignment object using the the query and sbjct sequences via the <b>get_aln()</b> method. Creation of alignment objects is not automatic when constructing the PsiBlastHSP.pm object since this level of functionality is not always required and would generate a lot of extra overhead when crunching many reports.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR</h2>
<p>Steve Chervitz &lt;sac-at-bioperl.org&gt;</p>
<p>See the FEEDBACK section for where to send bug reports and comments.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This software was originally developed in the Department of Genetics at Stanford University. I would also like to acknowledge my colleagues at Affymetrix for useful feedback.</p> <h2>SEE ALSO</h2>
<pre> Bio::Search::Hit::BlastHit.pm          - Blast hit object.
 Bio::Search::Result::BlastResult.pm    - Blast Result object.
 Bio::Seq.pm                            - Biosequence object
</pre> <h3>Links:</h3>
<pre> http://bio.perl.org/                       - Bioperl Project Homepage
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996-2001 Steve Chervitz. All Rights Reserved.</p> <h2>DISCLAIMER</h2>
<p>This software is provided &quot;as is&quot; without warranty of any kind.</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Usage     : $hsp = Bio::Search::HSP::PsiBlastHSP-&gt;new( %named_params );
           : Bio::Search::HSP::PsiBlastHSP.pm objects are constructed
           : automatically by Bio::SearchIO::BlastHitFactory.pm,
           : so there is no need for direct instantiation.
 Purpose   : Constructs a new PsiBlastHSP object and Initializes key variables
           : for the HSP.
 Returns   : A Bio::Search::HSP::PsiBlastHSP object
 Argument  : Named parameters:
           : Parameter keys are case-insensitive.
           :      -RAW_DATA  =&gt; array ref containing raw BLAST report data for
           :                    for a single HSP. This includes all lines
           :                    of the HSP alignment from a traditional BLAST
                                or PSI-BLAST (non-XML) report,
           :      -RANK         =&gt; integer (1..n).
           :      -PROGRAM      =&gt; string ('TBLASTN', 'BLASTP', etc.).
           :      -QUERY_NAME   =&gt; string, id of query sequence
           :      -HIT_NAME     =&gt; string, id of hit sequence
           :
 Comments  : Having the raw data allows this object to do lazy parsing of
           : the raw HSP data (i.e., not parsed until needed).
           :
           : Note that there is a fair amount of basic parsing that is
           : currently performed in this module that would be more appropriate
           : to do within a separate factory object.
           : This parsing code will likely be relocated and more initialization
           : parameters will be added to new().
           :
See Also   : L&lt;Bio::SeqFeature::SimilarityPair::new()&gt;, L&lt;Bio::SeqFeature::Similarity::new()&gt;
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : $alg = $hsp-&gt;algorithm();
 Function: Gets the algorithm specification that was used to obtain the hsp
           For BLAST, the algorithm denotes what type of sequence was aligned
           against what (BLASTN: dna-dna, BLASTP prt-prt, BLASTX translated
           dna-prt, TBLASTN prt-translated dna, TBLASTX translated
           dna-translated dna).
 Returns : a scalar string
 Args    : none
</pre> <h3><b>signif()</b></h3>
<pre> Usage     : $hsp_obj-&gt;signif()
 Purpose   : Get the P-value or Expect value for the HSP.
 Returns   : Float (0.001 or 1.3e-43)
           : Returns P-value if it is defined, otherwise, Expect value.
 Argument  : n/a
 Throws    : n/a
 Comments  : Provided for consistency with BlastHit::signif()
           : Support for returning the significance data in different
           : formats (e.g., exponent only), is not provided for HSP objects.
           : This is only available for the BlastHit or Blast object.
</pre>
<p>See Also : &quot;p&quot;, &quot;expect&quot;, <b>Bio::Search::Hit::BlastHit::signif()</b></p> <h3>evalue</h3>
<pre> Usage     : $hsp_obj-&gt;evalue()
 Purpose   : Get the Expect value for the HSP.
 Returns   : Float (0.001 or 1.3e-43)
 Argument  : n/a
 Throws    : n/a
 Comments  : Support for returning the expectation data in different
           : formats (e.g., exponent only), is not provided for HSP objects.
           : This is only available for the BlastHit or Blast object.
</pre>
<p>See Also : &quot;p&quot;</p> <h3>p</h3>
<pre> Usage     : $hsp_obj-&gt;p()
 Purpose   : Get the P-value for the HSP.
 Returns   : Float (0.001 or 1.3e-43) or undef if not defined.
 Argument  : n/a
 Throws    : n/a
 Comments  : P-value is not defined with NCBI Blast2 reports.
           : Support for returning the expectation data in different
           : formats (e.g., exponent only) is not provided for HSP objects.
           : This is only available for the BlastHit or Blast object.
</pre>
<p>See Also : &quot;expect&quot;</p> <h3>length</h3>
<pre> Usage     : $hsp-&gt;length( [seq_type] )
 Purpose   : Get the length of the aligned portion of the query or sbjct.
 Example   : $hsp-&gt;length('query')
 Returns   : integer
 Argument  : seq_type: 'query' | 'hit' or 'sbjct' | 'total'  (default = 'total')
             ('sbjct' is synonymous with 'hit')
 Throws    : n/a
 Comments  : 'total' length is the full length of the alignment
           : as reported in the denominators in the alignment section:
           : &quot;Identical = 34/120 Positives = 67/120&quot;.
</pre>
<p>See Also : &quot;gaps&quot;</p> <h3>gaps</h3>
<pre> Usage     : $hsp-&gt;gaps( [seq_type] )
 Purpose   : Get the number of gap characters in the query, sbjct, or total alignment.
           : Also can return query gap chars and sbjct gap chars as a two-element list
           : when in array context.
 Example   : $total_gaps      = $hsp-&gt;gaps();
           : ($qgaps, $sgaps) = $hsp-&gt;gaps();
           : $qgaps           = $hsp-&gt;gaps('query');
 Returns   : scalar context: integer
           : array context without args: (int, int) = ('queryGaps', 'sbjctGaps')
 Argument  : seq_type: 'query' or 'hit' or 'sbjct' or 'total'
           :  ('sbjct' is synonymous with 'hit')
           : (default = 'total', scalar context)
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Throws    : n/a
</pre>
<p>See Also : &quot;length&quot;, &quot;matches&quot;</p> <h3>frac_identical</h3>
<pre> Usage     : $hsp_object-&gt;frac_identical( [seq_type] );
 Purpose   : Get the fraction of identical positions within the given HSP.
 Example   : $frac_iden = $hsp_object-&gt;frac_identical('query');
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : seq_type: 'query' or 'hit' or 'sbjct' or 'total'
           :  ('sbjct' is synonymous with 'hit')
           : default = 'total' (but see comments below).
 Throws    : n/a
 Comments  : Different versions of Blast report different values for the total
           : length of the alignment. This is the number reported in the
           : denominators in the stats section:
           : &quot;Identical = 34/120 Positives = 67/120&quot;.
           : NCBI-BLAST uses the total length of the alignment (with gaps)
           : WU-BLAST uses the length of the query sequence (without gaps).
           : Therefore, when called without an argument or an argument of 'total',
           : this method will report different values depending on the
           : version of BLAST used.
           :
           : To get the fraction identical among only the aligned residues,
           : ignoring the gaps, call this method with an argument of 'query'
           : or 'sbjct' ('sbjct' is synonymous with 'hit').
</pre>
<p>See Also : &quot;frac_conserved&quot;, &quot;num_identical&quot;, &quot;matches&quot;</p> <h3>frac_conserved</h3>
<pre> Usage     : $hsp_object-&gt;frac_conserved( [seq_type] );
 Purpose   : Get the fraction of conserved positions within the given HSP.
           : (Note: 'conservative' positions are called 'positives' in the
           : Blast report.)
 Example   : $frac_cons = $hsp_object-&gt;frac_conserved('query');
 Returns   : Float (2-decimal precision, e.g., 0.75).
 Argument  : seq_type: 'query' or 'hit' or 'sbjct' or 'total'
           :  ('sbjct' is synonymous with 'hit')
           : default = 'total' (but see comments below).
 Throws    : n/a
 Comments  : Different versions of Blast report different values for the total
           : length of the alignment. This is the number reported in the
           : denominators in the stats section:
           : &quot;Identical = 34/120 Positives = 67/120&quot;.
           : NCBI-BLAST uses the total length of the alignment (with gaps)
           : WU-BLAST uses the length of the query sequence (without gaps).
           : Therefore, when called without an argument or an argument of 'total',
           : this method will report different values depending on the
           : version of BLAST used.
           :
           : To get the fraction conserved among only the aligned residues,
           : ignoring the gaps, call this method with an argument of 'query'
           : or 'sbjct'.
</pre>
<p>See Also : &quot;frac_conserved&quot;, &quot;num_conserved&quot;, &quot;matches&quot;</p> <h3>query_string</h3>
<pre> Title   : query_string
 Usage   : my $qseq = $hsp-&gt;query_string;
 Function: Retrieves the query sequence of this HSP as a string
 Returns : string
 Args    : none
</pre> <h3>hit_string</h3>
<pre> Title   : hit_string
 Usage   : my $hseq = $hsp-&gt;hit_string;
 Function: Retrieves the hit sequence of this HSP as a string
 Returns : string
 Args    : none
</pre> <h3>homology_string</h3>
<pre> Title   : homology_string
 Usage   : my $homo_string = $hsp-&gt;homology_string;
 Function: Retrieves the homology sequence for this HSP as a string.
         : The homology sequence is the string of symbols in between the
         : query and hit sequences in the alignment indicating the degree
         : of conservation (e.g., identical, similar, not similar).
 Returns : string
 Args    : none
</pre> <h3>expect</h3>
<p>See <b>Bio::Search::HSP::HSPI::expect()</b></p> <h3>rank</h3>
<pre> Usage     : $hsp-&gt;rank( [string] );
 Purpose   : Get the rank of the HSP within a given Blast hit.
 Example   : $rank = $hsp-&gt;rank;
 Returns   : Integer (1..n) corresponding to the order in which the HSP
             appears in the BLAST report.
</pre> <h3>to_string</h3>
<pre> Title   : to_string
 Usage   : print $hsp-&gt;to_string;
 Function: Returns a string representation for the Blast HSP.
           Primarily intended for debugging purposes.
 Example : see usage
 Returns : A string of the form:
           [PsiBlastHSP] &lt;rank&gt;
           e.g.:
           [BlastHit] 1
 Args    : None
</pre> <h3>_set_data</h3>
<pre> Usage     : called automatically during object construction.
 Purpose   : Parses the raw HSP section from a flat BLAST report and
             sets the query sequence, sbjct sequence, and the &quot;match&quot; data
           : which consists of the symbols between the query and sbjct lines
           : in the alignment.
 Argument  : Array (all lines for a single, complete HSP, from a raw,
             flat (i.e., non-XML) BLAST report)
 Throws    : Propagates any exceptions from the methods called (&quot;See Also&quot;)
</pre>
<p>See Also : &quot;_set_seq&quot;, &quot;_set_score_stats&quot;, &quot;_set_match_stats&quot;</p> <h3>_set_score_stats</h3>
<pre> Usage     : called automatically by _set_data()
 Purpose   : Sets various score statistics obtained from the HSP listing.
 Argument  : String with any of the following formats:
           : blast2:  Score = 30.1 bits (66), Expect = 9.2
           : blast2:  Score = 158.2 bits (544), Expect(2) = e-110
           : blast1:  Score = 410 (144.3 bits), Expect = 1.7e-40, P = 1.7e-40
           : blast1:  Score = 55 (19.4 bits), Expect = 5.3, Sum P(3) = 0.99
 Throws    : Exception if the stats cannot be parsed, probably due to a change
           : in the Blast report format.
</pre>
<p>See Also : &quot;_set_data&quot;</p> <h3>_set_match_stats</h3>
<pre> Usage     : Private method; called automatically by _set_data()
 Purpose   : Sets various matching statistics obtained from the HSP listing.
 Argument  : blast2: Identities = 23/74 (31%), Positives = 29/74 (39%), Gaps = 17/74 (22%)
           : blast2: Identities = 57/98 (58%), Positives = 74/98 (75%)
           : blast1: Identities = 87/204 (42%), Positives = 126/204 (61%)
           : blast1: Identities = 87/204 (42%), Positives = 126/204 (61%), Frame = -3
           : WU-blast: Identities = 310/553 (56%), Positives = 310/553 (56%), Strand = Minus / Plus
 Throws    : Exception if the stats cannot be parsed, probably due to a change
           : in the Blast report format.
 Comments  : The &quot;Gaps = &quot; data in the HSP header has a different meaning depending
           : on the type of Blast: for BLASTP, this number is the total number of
           : gaps in query+sbjct; for TBLASTN, it is the number of gaps in the
           : query sequence only. Thus, it is safer to collect the data
           : separately by examining the actual sequence strings as is done
           : in _set_seq().
</pre>
<p>See Also : &quot;_set_data&quot;, &quot;_set_seq&quot;</p> <h3>_set_seq_data</h3>
<pre> Usage     : called automatically when sequence data is requested.
 Purpose   : Sets the HSP sequence data for both query and sbjct sequences.
           : Includes: start, stop, length, gaps, and raw sequence.
 Argument  : n/a
 Throws    : Propagates any exception thrown by _set_match_seq()
 Comments  : Uses raw data stored by _set_data() during object construction.
           : These data are not always needed, so it is conditionally
           : executed only upon demand by methods such as gaps(), _set_residues(),
           : etc. _set_seq() does the dirty work.
</pre>
<p>See Also : &quot;_set_seq&quot;</p> <h3>_set_seq</h3>
<pre> Usage     : called automatically by _set_seq_data()
           : $hsp_obj-&gt;($seq_type, @data);
 Purpose   : Sets sequence information for both the query and sbjct sequences.
           : Directly counts the number of gaps in each sequence (if gapped Blast).
 Argument  : $seq_type = 'query' or 'sbjct'
           : @data = all seq lines with the form:
           : Query: 61  SPHNVKDRKEQNGSINNAISPTATANTSGSQQINIDSALRDRSSNVAAQPSLSDASSGSN 120
 Throws    : Exception if data strings cannot be parsed, probably due to a change
           : in the Blast report format.
 Comments  : Uses first argument to determine which data members to set
           : making this method sensitive data member name changes.
           : Behavior is dependent on the type of BLAST analysis (TBLASTN, BLASTP, etc).
 Warning   : Sequence endpoints are normalized so that start &lt; end. This affects HSPs
           : for TBLASTN/X hits on the minus strand. Normalization facilitates use
           : of range information by methods such as match().
</pre>
<p>See Also : &quot;_set_seq_data&quot;, &quot;matches&quot;, &quot;range&quot;, &quot;start&quot;, &quot;end&quot;</p> <h3>_set_residues</h3>
<pre> Usage     : called automatically when residue data is requested.
 Purpose   : Sets the residue numbers representing the identical and
           : conserved positions. These data are obtained by analyzing the
           : symbols between query and sbjct lines of the alignments.
 Argument  : n/a
 Throws    : Propagates any exception thrown by _set_seq_data() and _set_match_seq().
 Comments  : These data are not always needed, so it is conditionally
           : executed only upon demand by methods such as seq_inds().
           : Behavior is dependent on the type of BLAST analysis (TBLASTN, BLASTP, etc).
</pre>
<p>See Also : &quot;_set_seq_data&quot;, &quot;_set_match_seq&quot;, &quot;seq_inds&quot;</p> <h3>_set_match_seq</h3>
<pre> Usage     : $hsp_obj-&gt;_set_match_seq()
 Purpose   : Set the 'match' sequence for the current HSP (symbols in between
           : the query and sbjct lines.)
 Returns   : Array reference holding the match sequences lines.
 Argument  : n/a
 Throws    : Exception if the _matchList field is not set.
 Comments  : The match information is not always necessary. This method
           : allows it to be conditionally prepared.
           : Called by _set_residues&gt;() and seq_str().
</pre>
<p>See Also : &quot;_set_residues&quot;, &quot;seq_str&quot;</p> <h3>n</h3>
<pre> Usage     : $hsp_obj-&gt;n()
 Purpose   : Get the N value (num HSPs on which P/Expect is based).
           : This value is not defined with NCBI Blast2 with gapping.
 Returns   : Integer or null string if not defined.
 Argument  : n/a
 Throws    : n/a
 Comments  : The 'N' value is listed in parenthesis with P/Expect value:
           : e.g., P(3) = 1.2e-30  ---&gt; (N = 3).
           : Not defined in NCBI Blast2 with gaps.
           : This typically is equal to the number of HSPs but not always.
           : To obtain the number of HSPs, use Bio::Search::Hit::BlastHit::num_hsps().
</pre>
<p>See Also : <b>Bio::SeqFeature::SimilarityPair::score()</b></p> <h3>matches</h3>
<pre> Usage     : $hsp-&gt;matches([seq_type], [start], [stop]);
 Purpose   : Get the total number of identical and conservative matches
           : in the query or sbjct sequence for the given HSP. Optionally can
           : report data within a defined interval along the seq.
           : (Note: 'conservative' matches are called 'positives' in the
           : Blast report.)
 Example   : ($id,$cons) = $hsp_object-&gt;matches('hit');
           : ($id,$cons) = $hsp_object-&gt;matches('query',300,400);
 Returns   : 2-element array of integers
 Argument  : (1) seq_type = 'query' or 'hit' or 'sbjct' (default = query)
           :  ('sbjct' is synonymous with 'hit')
           : (2) start = Starting coordinate (optional)
           : (3) stop  = Ending coordinate (optional)
 Throws    : Exception if the supplied coordinates are out of range.
 Comments  : Relies on seq_str('match') to get the string of alignment symbols
           : between the query and sbjct lines which are used for determining
           : the number of identical and conservative matches.
</pre>
<p>See Also : &quot;length&quot;, &quot;gaps&quot;, &quot;seq_str&quot;, <b>Bio::Search::Hit::BlastHit::_adjust_contigs()</b></p> <h3>num_identical</h3>
<pre> Usage     : $hsp_object-&gt;num_identical();
 Purpose   : Get the number of identical positions within the given HSP.
 Example   : $num_iden = $hsp_object-&gt;num_identical();
 Returns   : integer
 Argument  : n/a
 Throws    : n/a
</pre>
<p>See Also : &quot;num_conserved&quot;, &quot;frac_identical&quot;</p> <h3>num_conserved</h3>
<pre> Usage     : $hsp_object-&gt;num_conserved();
 Purpose   : Get the number of conserved positions within the given HSP.
 Example   : $num_iden = $hsp_object-&gt;num_conserved();
 Returns   : integer
 Argument  : n/a
 Throws    : n/a
</pre>
<p>See Also : &quot;num_identical&quot;, &quot;frac_conserved&quot;</p> <h3>range</h3>
<pre> Usage     : $hsp-&gt;range( [seq_type] );
 Purpose   : Gets the (start, end) coordinates for the query or sbjct sequence
           : in the HSP alignment.
 Example   : ($query_beg, $query_end) = $hsp-&gt;range('query');
           : ($hit_beg, $hit_end) = $hsp-&gt;range('hit');
 Returns   : Two-element array of integers
 Argument  : seq_type = string, 'query' or 'hit' or 'sbjct'  (default = 'query')
           :  ('sbjct' is synonymous with 'hit')
 Throws    : n/a
</pre>
<p>See Also : &quot;start&quot;, &quot;end&quot;</p> <h3>start</h3>
<pre> Usage     : $hsp-&gt;start( [seq_type] );
 Purpose   : Gets the start coordinate for the query, sbjct, or both sequences
           : in the HSP alignment.
           : NOTE: Start will always be less than end.
           : To determine strand, use $hsp-&gt;strand()
 Example   : $query_beg = $hsp-&gt;start('query');
           : $hit_beg = $hsp-&gt;start('hit');
           : ($query_beg, $hit_beg) = $hsp-&gt;start();
 Returns   : scalar context: integer
           : array context without args: list of two integers
 Argument  : In scalar context: seq_type = 'query' or 'hit' or 'sbjct' (default= 'query')
           :  ('sbjct' is synonymous with 'hit')
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Throws    : n/a
</pre>
<p>See Also : &quot;end&quot;, &quot;range&quot;</p> <h3>end</h3>
<pre> Usage     : $hsp-&gt;end( [seq_type] );
 Purpose   : Gets the end coordinate for the query, sbjct, or both sequences
           : in the HSP alignment.
           : NOTE: Start will always be less than end.
           : To determine strand, use $hsp-&gt;strand()
 Example   : $query_end = $hsp-&gt;end('query');
           : $hit_end = $hsp-&gt;end('hit');
           : ($query_end, $hit_end) = $hsp-&gt;end();
 Returns   : scalar context: integer
           : array context without args: list of two integers
 Argument  : In scalar context: seq_type = 'query' or 'hit' or 'sbjct' (default= 'query')
           :  ('sbjct' is synonymous with 'hit')
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Throws    : n/a
</pre>
<p>See Also : &quot;start&quot;, &quot;range&quot;, &quot;strand&quot;</p> <h3>strand</h3>
<pre> Usage     : $hsp_object-&gt;strand( [seq_type] )
 Purpose   : Get the strand of the query or sbjct sequence.
 Example   : print $hsp-&gt;strand('query');
           : ($query_strand, $hit_strand) = $hsp-&gt;strand();
 Returns   : -1, 0, or 1
           : -1 = Minus strand, +1 = Plus strand
           : Returns 0 if strand is not defined, which occurs
           : for BLASTP reports, and the query of TBLASTN
           : as well as the hit if BLASTX reports.
           : In scalar context without arguments, returns queryStrand value.
           : In array context without arguments, returns a two-element list
           :    of strings (queryStrand, sbjctStrand).
           : Array context can be &quot;induced&quot; by providing an argument of 'list' or 'array'.
 Argument  : seq_type: 'query' or 'hit' or 'sbjct' or undef
           :  ('sbjct' is synonymous with 'hit')
 Throws    : n/a
</pre>
<p>See Also : &quot;_set_seq&quot;, &quot;_set_match_stats&quot;</p> <h3>seq</h3>
<pre> Usage     : $hsp-&gt;seq( [seq_type] );
 Purpose   : Get the query or sbjct sequence as a Bio::Seq.pm object.
 Example   : $seqObj = $hsp-&gt;seq('query');
 Returns   : Object reference for a Bio::Seq.pm object.
 Argument  : seq_type = 'query' or 'hit' or 'sbjct' (default = 'query').
           :  ('sbjct' is synonymous with 'hit')
 Throws    : Propagates any exception that occurs during construction
           : of the Bio::Seq.pm object.
 Comments  : The sequence is returned in an array of strings corresponding
           : to the strings in the original format of the Blast alignment.
           : (i.e., same spacing).
</pre>
<p>See Also : &quot;seq_str&quot;, &quot;seq_inds&quot;, Bio::Seq</p> <h3>seq_str</h3>
<pre> Usage     : $hsp-&gt;seq_str( seq_type );
 Purpose   : Get the full query, sbjct, or 'match' sequence as a string.
           : The 'match' sequence is the string of symbols in between the
           : query and sbjct sequences.
 Example   : $str = $hsp-&gt;seq_str('query');
 Returns   : String
 Argument  : seq_Type = 'query' or 'hit' or 'sbjct' or 'match'
           :  ('sbjct' is synonymous with 'hit')
 Throws    : Exception if the argument does not match an accepted seq_type.
 Comments  : Calls _set_seq_data() to set the 'match' sequence if it has
           : not been set already.
</pre>
<p>See Also : &quot;seq&quot;, &quot;seq_inds&quot;, &quot;_set_match_seq&quot;</p> <h3>seq_inds</h3>
<pre> Usage     : $hsp-&gt;seq_inds( seq_type, class, collapse );
 Purpose   : Get a list of residue positions (indices) for all identical
           : or conserved residues in the query or sbjct sequence.
 Example   : @s_ind = $hsp-&gt;seq_inds('query', 'identical');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved');
           : @h_ind = $hsp-&gt;seq_inds('hit', 'conserved', 1);
 Returns   : List of integers
           : May include ranges if collapse is true.
 Argument  : seq_type  = 'query' or 'hit' or 'sbjct'  (default = query)
           :  ('sbjct' is synonymous with 'hit')
           : class     = 'identical' or 'conserved' (default = identical)
           :              (can be shortened to 'id' or 'cons')
           :              (actually, anything not 'id' will evaluate to 'conserved').
           : collapse  = boolean, if true, consecutive positions are merged
           :             using a range notation, e.g., &quot;1 2 3 4 5 7 9 10 11&quot;
           :             collapses to &quot;1-5 7 9-11&quot;. This is useful for
           :             consolidating long lists. Default = no collapse.
 Throws    : n/a.
 Comments  : Calls _set_residues() to set the 'match' sequence if it has
           : not been set already.
</pre>
<p>See Also : &quot;seq&quot;, &quot;_set_residues&quot;, <b>Bio::Search::BlastUtils::collapse_nums()</b>, <b>Bio::Search::Hit::BlastHit::seq_inds()</b></p> <h3>get_aln</h3>
<pre> Usage     : $hsp-&gt;get_aln()
 Purpose   : Get a Bio::SimpleAlign object constructed from the query + sbjct
           : sequences of the present HSP object.
 Example   : $aln_obj = $hsp-&gt;get_aln();
 Returns   : Object reference for a Bio::SimpleAlign.pm object.
 Argument  : n/a.
 Throws    : Propagates any exception ocurring during the construction of
           : the Bio::SimpleAlign object.
 Comments  : Requires Bio::SimpleAlign.
           : The Bio::SimpleAlign object is constructed from the query + sbjct
           : sequence objects obtained by calling seq().
           : Gap residues are included (see $GAP_SYMBOL).
</pre>
<p>See Also : &quot;seq&quot;, Bio::SimpleAlign</p> <h2>FOR DEVELOPERS ONLY</h2> <h3>Data Members</h3>
<p>Information about the various data members of this module is provided for those wishing to modify or understand the code. Two things to bear in mind:</p>
<dl> 
<dt>1 Do NOT rely on these in any code outside of this module.</dt> 
<dd>All data members are prefixed with an underscore to signify that they are private. Always use accessor methods. If the accessor doesn't exist or is inadequate, create or modify an accessor (and let me know, too!).</dd> 
<dt>2 This documentation may be incomplete and out of date.</dt> 
<dd>It is easy for these data member descriptions to become obsolete as this module is still evolving. Always double check this info and search for members not described here.</dd>
</dl>
<p>An instance of Bio::Search::HSP::PsiBlastHSP.pm is a blessed reference to a hash containing all or some of the following fields:</p>

<pre> FIELD           VALUE
 --------------------------------------------------------------
 (member names are mostly self-explanatory)
 _score              :
 _bits               :
 _p                  :
 _n                  : Integer. The 'N' value listed in parenthesis with P/Expect value:
                     : e.g., P(3) = 1.2e-30  ---&gt; (N = 3).
                     : Not defined in NCBI Blast2 with gaps.
                     : To obtain the number of HSPs, use Bio::Search::Hit::BlastHit::num_hsps().
 _expect             :
 _queryLength        :
 _queryGaps          :
 _queryStart         :
 _queryStop          :
 _querySeq           :
 _sbjctLength        :
 _sbjctGaps          :
 _sbjctStart         :
 _sbjctStop          :
 _sbjctSeq           :
 _matchSeq           : String. Contains the symbols between the query and sbjct lines
                       which indicate identical (letter) and conserved ('+') matches
                       or a mismatch (' ').
 _numIdentical       :
 _numConserved       :
 _identicalRes_query :
 _identicalRes_sbjct :
 _conservedRes_query :
 _conservedRes_sbjct :
 _match_indent       : The number of leading space characters on each line containing
                       the match symbols. _match_indent is 13 in this example:
                         Query:   285 QNSAPWGLARISHRERLNLGSFNKYLYDDDAG
                                      Q +APWGLARIS       G+ + Y YD+ AG
                         ^^^^^^^^^^^^^
</pre>
