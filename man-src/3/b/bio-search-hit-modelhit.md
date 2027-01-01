---
title: "Bio::Search::Hit::ModelHit(3)"
name: "bio-search-hit-modelhit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-hit-modelhit/"
description: "Bio::Search::Hit::ModelHit – A model-based implementation of the Bio::Search::Hit::HitI interface"
---

<p>Bio::Search::Hit::ModelHit – A model-based implementation of the Bio::Search::Hit::HitI interface</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Search::Hit::ModelHit;
    my $hit = Bio::Search::Hit::ModelHit-&gt;new(-algorithm =&gt; 'rnamotif');
    # typically one gets HitI objects from a SearchIO stream via a ResultI
    use Bio::SearchIO;
    my $parser = Bio::SearchIO-&gt;new(-format =&gt; 'infernal', -file =&gt; 'trap.inf');
    my $result = $parser-&gt;next_result;
    my $hit    = $result-&gt;next_hit;</code></pre><h2>DESCRIPTION</h2>
<p>This object handles the hit data from a database search using models or descriptors instead of sequences, such as Infernal, HMMER, RNAMotif, etc.</p>
<p>Unless you're writing a parser, you won't ever need to create a ModelHit or any other HitI-implementing object. If you use the SearchIO system, HitI objects are created automatically from a SearchIO stream which returns Bio::Search::Hit::HitI objects.</p>
<p>Note that several HitI-based methods have been overridden from ModelHit due to their unreliability when dealing with queries that aren't sequence-based. It may be possible to reimplement these at a later point, but for the time being they will throw warnings and return w/o results.</p>
<p>For documentation on what you can do with ModelHit (and other HitI objects), please see the API documentation in Bio::Search::Hit::HitI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Chris Fields</h2>
<p>Email cjfields at bioperl dot org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>HitI methods implemented in parent class Bio::Search::Hit::ModelHit</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Search::Hit::ModelHit-&gt;new();
 Function: Builds a new Bio::Search::Hit::ModelHit object
 Returns : Bio::Search::Hit::ModelHit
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
 Throws    : Exception if HSPs have not been set.
 Comments  : Calling n() on such reports will result in a call to num_hsps().
           : The num_hsps() method will count the actual number of
           : HSPs in the alignment listing, which may exceed N in
           : some cases.
</pre>
<p>See Also : <b>num_hsps()</b></p> <h3>p</h3>
<pre> Usage     : $hit_object-&gt;p( [format] );
 Purpose   : Get the P-value for the best HSP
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
<p>See Also : <b>expect()</b>, <b>signif()</b>, <b>Bio::Search::SearchUtils::get_exponent()</b></p> <h3>hsp</h3>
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
<p>See Also : <b>hsps()</b>, num_hsps()</p> <h3>rank</h3>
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
</pre> <h2>ModelHit methods overridden in ModelHit</h2>
<p>The following methods have been overridden due to their current reliance on sequence-based queries. They may be implemented in future versions of this class.</p> <h3>length_aln</h3> <h3>gaps</h3> <h3>matches</h3> <h3>start</h3> <h3>end</h3> <h3>range</h3> <h3>frac_identical</h3> <h3>frac_conserved</h3> <h3>frac_aligned_query</h3> <h3>frac_aligned_hit</h3> <h3>num_unaligned_hit</h3> <h3>num_unaligned_query</h3> <h3>seq_inds</h3> <h3>strand</h3> <h3>frame</h3> <h3>logical_length</h3>
