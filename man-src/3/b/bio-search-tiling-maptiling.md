---
title: "Bio::Search::Tiling::MapTiling(3)"
name: "bio-search-tiling-maptiling"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-tiling-maptiling/"
description: "Bio::Search::Tiling::MapTiling – An implementation of an HSP tiling algorithm, with methods to obtain frequently-requested statistics"
---

<p>Bio::Search::Tiling::MapTiling – An implementation of an HSP tiling algorithm, with methods to obtain frequently-requested statistics</p> <h2>SYNOPSIS</h2>
<pre><code> # get a BLAST $hit from somewhere, then
 $tiling = Bio::Search::Tiling::MapTiling-&gt;new($hit);
 # stats
 $numID = $tiling-&gt;identities();
 $numCons = $tiling-&gt;conserved();
 $query_length = $tiling-&gt;length('query');
 $subject_length = $tiling-&gt;length('subject'); # or...
 $subject_length = $tiling-&gt;length('hit');
 # get a visual on the coverage map
 print $tiling-&gt;coverage_map_as_text('query',$context,'LEGEND');
 # tilings
 $context = $tiling-&gt;_context( -type =&gt; 'subject', -strand=&gt; 1, -frame=&gt;1);
 @covering_hsps_for_subject = $tiling-&gt;next_tiling('subject',$context);
 $context = $tiling-&gt;_context( -type =&gt; 'query', -strand=&gt; -1, -frame=&gt;0);
 @covering_hsps_for_query   = $tiling-&gt;next_tiling('query', $context);</code></pre><h2>DESCRIPTION</h2>
<p>Frequently, users want to use a set of high-scoring pairs (HSPs) obtained from a BLAST or other search to assess the overall level of identity, conservation, or coverage represented by matches between a subject and a query sequence. Because a set of HSPs frequently describes multiple overlapping sequence fragments, a simple summation of statistics over the HSPs will generally overestimate those statistics. To obtain an accurate estimate of global hit statistics, a 'tiling' of HSPs onto either the subject or the query sequence must be performed, in order to properly correct for this.</p>
<p>This module will execute a tiling algorithm on a given hit based on an interval decomposition I'm calling the &quot;coverage map&quot;. Internal object methods compute the various statistics, which are then stored in appropriately-named public object attributes. See Bio::Search::Tiling::MapTileUtils for more info on the algorithm.</p> <h3>STRAND/FRAME CONTEXTS</h3>
<p>In BLASTX, TBLASTN, and TBLASTX reports, strand and frame information are reported for the query, subject, or query and subject, respectively, for each HSP. Tilings for these sequence types are only meaningful when they include HSPs in the same strand and frame, or &quot;context&quot;. So, in these situations, the context must be specified in the method calls or the methods will throw.</p>
<p>Contexts are specified as strings: &quot;[ 'all' | [m|p][_|0|1|2] ]&quot;, where &quot;all&quot; = all HSPs (will throw if context must be specified), &quot;m&quot; = minus strand, &quot;p&quot; = plus strand, and &quot;_&quot; = no frame info, &quot;0,1,2&quot; = respective (absolute) frame. The &quot;_make_context_key&quot; method will convert a (strand, frame) specification to a context string, e.g.:</p>

<pre>    $context = $self-&gt;_context(-type=&gt;'query', -strand=&gt;-1, -frame=&gt;-2);
</pre>
<p>returns &quot;m2&quot;.</p>
<p>The contexts present among the HSPs in a hit are identified and stored for convenience upon object construction. These are accessed off the object with the &quot;contexts&quot; method. If contexts don't apply for the given report, this returns &quot;('all')&quot;.</p> <h2>TILED ALIGNMENTS</h2>
<p>The experimental method &quot;get_tiled_alns&quot; in ALIGNMENTS will use a tiling to concatenate tiled hsps into a series of Bio::SimpleAlign objects:</p>

<pre> @alns = $tiling-&gt;get_tiled_alns($type, $context);
</pre>
<p>Each alignment contains two sequences with ids 'query' and 'subject', and consists of a concatenation of tiling HSPs which overlap or are directly adjacent. The alignment are returned in $type sequence order. When HSPs overlap, the alignment sequence is taken from the HSP which comes first in the coverage map array.</p>
<p>The sequences in each alignment contain features (even though they are Bio::LocatableSeq objects) which map the original query/subject coordinates to the new alignment sequence coordinates. You can determine the original BLAST fragments this way:</p>

<pre> $aln = ($tiling-&gt;get_tiled_alns)[0];
 $qseq = $aln-&gt;get_seq_by_id('query');
 $hseq = $aln-&gt;get_seq_by_id('subject');
 foreach my $feat ($qseq-&gt;get_SeqFeatures) {
    $org_start = ($feat-&gt;get_tag_values('query_start'))[0];
    $org_end = ($feat-&gt;get_tag_values('query_end'))[0];
    # original fragment as represented in the tiled alignment:
    $org_fragment = $feat-&gt;seq;
 }
 foreach my $feat ($hseq-&gt;get_SeqFeatures) {
    $org_start = ($feat-&gt;get_tag_values('subject_start'))[0];
    $org_end = ($feat-&gt;get_tag_values('subject_end'))[0];
    # original fragment as represented in the tiled alignment:
    $org_fragment = $feat-&gt;seq;
 }
</pre> <h2>DESIGN NOTE</h2>
<p>The major calculations are made just-in-time, and then memoized. So, for example, for a given MapTiling object, a coverage map would usually be calculated only once (for the query), and at most twice (if the subject perspective is also desired), and then only when a statistic is first accessed. Afterward, the map and/or any statistic is read from storage. So feel free to call the statistic methods frequently if it suits you.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mark A. Jensen</h2>
<p>Email maj -at- fortinbras -dot- us</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = new Bio::Search::Tiling::GenericTiling();
 Function: Builds a new Bio::Search::Tiling::GenericTiling object 
 Returns : an instance of Bio::Search::Tiling::GenericTiling
 Args    : -hit    =&gt; $a_Bio_Search_Hit_HitI_object
           general filter function:
           -hsp_filter =&gt; sub { my $this_hsp = shift; 
                                ...;
                                return 1 if $wanted;
                                return 0; }
</pre> <h2>TILING ITERATORS</h2> <h3>next_tiling</h3>
<pre> Title   : next_tiling
 Usage   : @hsps = $self-&gt;next_tiling($type);
 Function: Obtain a tiling: a minimal set of HSPs covering the $type
           ('hit', 'subject', 'query') sequence
 Example :
 Returns : an array of HSPI objects
 Args    : scalar $type: one of 'hit', 'subject', 'query', with
           'subject' an alias for 'hit'
</pre> <h3>rewind_tilings</h3>
<pre> Title   : rewind_tilings
 Usage   : $self-&gt;rewind_tilings($type)
 Function: Reset the next_tilings($type) iterator
 Example :
 Returns : True on success
 Args    : scalar $type: one of 'hit', 'subject', 'query';
           default is 'query'
</pre> <h2>ALIGNMENTS</h2> <h3><b>get_tiled_alns()</b></h3>
<pre> Title   : get_tiled_alns
 Usage   : @alns = $tiling-&gt;get_tiled_alns($type, $context)
 Function: Use a tiling to construct a minimal set of alignment 
           objects covering the region specified by $type/$context
           by splicing adjacent HSP tiles
 Returns : an array of Bio::SimpleAlign objects; see Note below
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
           scalar $context: strand/frame context string
           Following $type and $context, an array of 
           ordered, tiled HSP objects can be specified; this is 
           the tiling that will directly the alignment construction
           default -- the first tiling provided by a tiling iterator
 Notes   : Each returned alignment is a concatenation of adjacent tiles.
           The set of alignments will cover all regions described by the 
           $type/$context pair in the hit. The pair of sequences in each 
           alignment have ids 'query' and 'subject', and each sequence 
           possesses SeqFeatures that map the original query or subject 
           coordinates to the sequence coordinates in the tiled alignment.
</pre> <h2>STATISTICS</h2> <h3>identities</h3>
<pre> Title   : identities
 Usage   : $tiling-&gt;identities($type, $action, $context)
 Function: Retrieve the calculated number of identities for the invocant
 Example : 
 Returns : value of identities (a scalar)
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
           option scalar $action: one of 'exact', 'est', 'fast', 'max'
           default is 'exact'
           option scalar $context: strand/frame context string
 Note    : getter only
</pre> <h3>conserved</h3>
<pre> Title   : conserved
 Usage   : $tiling-&gt;conserved($type, $action)
 Function: Retrieve the calculated number of conserved sites for the invocant
 Example : 
 Returns : value of conserved (a scalar)
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
           option scalar $action: one of 'exact', 'est', 'fast', 'max'
           default is 'exact'
           option scalar $context: strand/frame context string
 Note    : getter only
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : $tiling-&gt;length($type, $action, $context)
 Function: Retrieve the total length of aligned residues for 
           the seq $type
 Example : 
 Returns : value of length (a scalar)
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
           option scalar $action: one of 'exact', 'est', 'fast', 'max'
           default is 'exact'
           option scalar $context: strand/frame context string
 Note    : getter only
</pre> <h3>frac</h3>
<pre> Title   : frac
 Usage   : $tiling-&gt;frac($type, $denom, $action, $context, $method)
 Function: Return the fraction of sequence length consisting
           of desired kinds of pairs (given by $method), 
           with respect to $denom
 Returns : scalar float
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -denom =&gt; one of 'total', 'aligned'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
           -method =&gt; one of 'identical', 'conserved'
 Note    : $denom == 'aligned', return desired_stat/num_aligned
           $denom == 'total', return desired_stat/_reported_length
             (i.e., length of the original input sequences)
 Note    : In keeping with the spirit of Bio::Search::HSP::HSPI, 
           reported lengths of translated dna are reduced by 
           a factor of 3, to provide fractions relative to 
           amino acid coordinates.
</pre> <h3>frac_identical</h3>
<pre> Title   : frac_identical
 Usage   : $tiling-&gt;frac_identical($type, $denom, $action, $context)
 Function: Return the fraction of sequence length consisting
           of identical pairs, with respect to $denom
 Returns : scalar float
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -denom =&gt; one of 'total', 'aligned'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
 Note    : $denom == 'aligned', return conserved/num_aligned
           $denom == 'total', return conserved/_reported_length
             (i.e., length of the original input sequences)
 Note    : In keeping with the spirit of Bio::Search::HSP::HSPI, 
           reported lengths of translated dna are reduced by 
           a factor of 3, to provide fractions relative to 
           amino acid coordinates. 
 Note    : This an alias that calls frac()
</pre> <h3>frac_conserved</h3>
<pre> Title   : frac_conserved
 Usage   : $tiling-&gt;frac_conserved($type, $denom, $action, $context)
 Function: Return the fraction of sequence length consisting
           of conserved pairs, with respect to $denom
 Returns : scalar float
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -denom =&gt; one of 'total', 'aligned'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
 Note    : $denom == 'aligned', return conserved/num_aligned
           $denom == 'total', return conserved/_reported_length
             (i.e., length of the original input sequences)
 Note    : In keeping with the spirit of Bio::Search::HSP::HSPI, 
           reported lengths of translated dna are reduced by 
           a factor of 3, to provide fractions relative to 
           amino acid coordinates. 
 Note    : This an alias that calls frac()
</pre> <h3>frac_aligned</h3>
<pre> Title   : frac_aligned
 Aliases : frac_aligned_query - frac_aligned(-type=&gt;'query',...)
           frac_aligned_hit   - frac_aligned(-type=&gt;'hit',...)
 Usage   : $tiling-&gt;frac_aligned(-type=&gt;$type,
                                 -action=&gt;$action,
                                 -context=&gt;$context)
 Function: Return the fraction of input sequence length
           that was aligned by the algorithm
 Returns : scalar float
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
</pre> <h3>num_aligned</h3>
<pre> Title   : num_aligned
 Usage   : $tiling-&gt;num_aligned(-type=&gt;$type)
 Function: Return the number of residues of sequence $type
           that were aligned by the algorithm
 Returns : scalar int
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
 Note    : Since this is calculated from reported coordinates,
           not symbol string counts, it is already in terms of
           &quot;logical length&quot;
 Note    : Aliases length()
</pre> <h3>num_unaligned</h3>
<pre> Title   : num_unaligned
 Usage   : $tiling-&gt;num_unaligned(-type=&gt;$type)
 Function: Return the number of residues of sequence $type
           that were left unaligned by the algorithm
 Returns : scalar int
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -action =&gt; one of 'exact', 'est', 'fast', 'max'
           -context =&gt; strand/frame context string
 Note    : Since this is calculated from reported coordinates,
           not symbol string counts, it is already in terms of
           &quot;logical length&quot;
</pre> <h3>range</h3>
<pre> Title   : range
 Usage   : $tiling-&gt;range(-type=&gt;$type)
 Function: Returns the extent of the longest tiling
           as ($min_coord, $max_coord)
 Returns : array of two scalar integers
 Args    : -type =&gt; one of 'hit', 'subject', 'query'
           -context =&gt; strand/frame context string
</pre> <h2>ACCESSORS</h2> <h3>coverage_map</h3>
<pre> Title   : coverage_map
 Usage   : $map = $tiling-&gt;coverage_map($type)
 Function: Property to contain the coverage map calculated
           by _calc_coverage_map() - see that for 
           details
 Example : 
 Returns : value of coverage_map_$type as an array
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
 Note    : getter
</pre> <h3>coverage_map_as_text</h3>
<pre> Title   : coverage_map_as_text
 Usage   : $tiling-&gt;coverage_map_as_text($type, $legend_flag)
 Function: Format a text-graphic representation of the
           coverage map
 Returns : an array of scalar strings, suitable for printing
 Args    : $type: one of 'query', 'hit', 'subject'
           $context: strand/frame context string
           $legend_flag: boolean; add a legend indicating
            the actual interval coordinates for each component
            interval and hsp (in the $type sequence context)
 Example : print $tiling-&gt;coverage_map_as_text('query',1);
</pre> <h3>hit</h3>
<pre> Title   : hit
 Usage   : $tiling-&gt;hit
 Function: 
 Example : 
 Returns : The HitI object associated with the invocant
 Args    : none
 Note    : getter only
</pre> <h3>hsps</h3>
<pre> Title   : hsps
 Usage   : $tiling-&gt;hsps()
 Function: Container for the HSP objects associated with invocant
 Example : 
 Returns : an array of hsps associated with the hit
 Args    : on set, new value (an arrayref or undef, optional)
</pre> <h3>contexts</h3>
<pre> Title   : contexts
 Usage   : @contexts = $tiling-&gt;context($type) or
           @indices = $tiling-&gt;context($type, $context)
 Function: Retrieve the set of available contexts in the hit,
           or the indices of hsps having the given context
           (integer indices for the array returned by $self-&gt;hsps)
 Returns : array of scalar context strings or 
           array of scalar positive integers
           undef if no hsps in given context
 Args    : $type: one of 'query', 'hit', 'subject'
           optional $context: context string
</pre> <h3>mapping</h3>
<pre> Title   : mapping
 Usage   : $tiling-&gt;mapping($type)
 Function: Retrieve the mapping coefficient for the sequence type
           based on the underlying algorithm
 Returns : scalar integer (mapping coefficient)
 Args    : $type: one of 'query', 'hit', 'subject'
 Note    : getter only (set in constructor)
</pre> <h3>default_context</h3>
<pre> Title   : default_context
 Usage   : $tiling-&gt;default_context($type)
 Function: Retrieve the default strand/frame context string
           for the sequence type based on the underlying algorithm
 Returns : scalar string (context string)
 Args    : $type: one of 'query', 'hit', 'subject'
 Note    : getter only (set in constructor)
</pre> <h3>algorithm</h3>
<pre> Title   : algorithm
 Usage   : $tiling-&gt;algorithm
 Function: Retrieve the algorithm name associated with the 
           invocant's hit object
 Returns : scalar string 
 Args    : none
 Note    : getter only (set in constructor)
</pre> <h2>&quot;PRIVATE&quot; METHODS</h2> <h3>Calculators</h3>
<p>See Bio::Search::Tiling::MapTileUtils for lower level calculation methods.</p> <h3>_calc_coverage_map</h3>
<pre> Title   : _calc_coverage_map
 Usage   : $tiling-&gt;_calc_coverage_map($type)
 Function: Calculates the coverage map for the object's associated
           hit from the perspective of the desired $type (see Args:) 
           and sets the coverage_map() property
 Returns : True on success
 Args    : optional scalar $type: one of 'hit'|'subject'|'query'
           default is 'query'
 Note    : The &quot;coverage map&quot; is an array with the following format:
           ( [ $component_interval =&gt; [ @containing_hsps ] ], ... ),
           where $component_interval is a closed interval (see 
           DESCRIPTION) of the form [$a0, $a1] with $a0 &lt;= $a1, and
           @containing_hsps is an array of all HspI objects in the hit 
           which completely contain the $component_interval.
           The set of $component_interval's is a disjoint decomposition
           of the minimum set of minimal intervals that completely
           cover the hit's HSPs (from the perspective of the $type)
 Note    : This calculates the map for all strand/frame contexts available
           in the hit
</pre> <h3>_calc_stats</h3>
<pre> Title   : _calc_stats
 Usage   : $tiling-&gt;_calc_stats($type, $action, $context)
 Function: Calculates [estimated] tiling statistics (identities, conserved sites
           length) and sets the public accessors
 Returns : True on success
 Args    : scalar $type: one of 'hit', 'subject', 'query'
           default is 'query'
           optional scalar $action: requests calculation method
            currently one of 'exact', 'est', 'fast', 'max'
           option scalar $context: strand/frame context string
 Note    : Action: The statistics are calculated by summing quantities
           over the disjoint component intervals, taking into account
           coverage of those intervals by multiple HSPs. The action
           tells the algorithm how to obtain those quantities--
           'exact' will use Bio::Search::HSP::HSPI::matches
            to count the appropriate segment of the homology string;
           'est' will estimate the statistics by multiplying the 
            fraction of the HSP overlapped by the component interval
            (see MapTileUtils) by the BLAST-reported identities/postives
            (this may be convenient for BLAST summary report formats)
           * Both exact and est take the average over the number of HSPs
             that overlap the component interval.
           'max' uses the exact method to calculate the statistics, 
            and returns only the maximum identites/positives over 
            overlapping HSP for the component interval. No averaging
            is involved here.
           'fast' doesn't involve tiling at all (hence the name),
            but it seems like a very good estimate, and uses only
            reported values, and so does not require sequence data. It
            calculates an average of reported identities, conserved
            sites, and lengths, over unmodified hsps in the hit,
            weighted by the length of the hsps.
</pre> <h3>Tiling Helper Methods</h3> <h3>_make_tiling_iterator</h3>
<pre> Title   : _make_tiling_iterator
 Usage   : $self-&gt;_make_tiling_iterator($type)
 Function: Create an iterator code ref that will step through all 
           minimal combinations of HSPs that produce complete coverage
           of the $type ('hit', 'subject', 'query') sequence, 
           and set the correct iterator property of the invocant
 Example :
 Returns : The iterator
 Args    : scalar $type, one of 'hit', 'subject', 'query';
           default is 'query'
</pre> <h3>_tiling_iterator</h3>
<pre> Title   : _tiling_iterator
 Usage   : $tiling-&gt;_tiling_iterator($type,$context)
 Function: Retrieve the tiling iterator coderef for the requested 
           $type ('hit', 'subject', 'query')
 Example : 
 Returns : coderef to the desired iterator
 Args    : scalar $type, one of 'hit', 'subject', 'query'
           default is 'query'
           option scalar $context: strand/frame context string
 Note    : getter only
</pre> <h3>Construction Helper Methods</h3>
<p>See also Bio::Search::Tiling::MapTileUtils.</p> <h3>_make_context_key</h3>
<pre> Title   : _make_context_key
 Alias   : _context
 Usage   : $tiling-&gt;_make_context_key(-strand =&gt; $strand, -frame =&gt; $frame)
 Function: create a string indicating strand/frame context; serves as 
           component of memoizing hash keys
 Returns : scalar string
 Args    : -type =&gt; one of ('query', 'hit', 'subject')
           -strand =&gt; one of (1,0,-1)
           -frame  =&gt; one of (-2, 1, 0, 1, -2)
           called w/o args: returns 'all'
</pre> <h3>_context</h3>
<pre> Title   : _context
 Alias   : _make_context_key
 Usage   : $tiling-&gt;_make_context_key(-strand =&gt; $strand, -frame =&gt; $frame)
 Function: create a string indicating strand/frame context; serves as 
           component of memoizing hash keys
 Returns : scalar string
 Args    : -type =&gt; one of ('query', 'hit', 'subject')
           -strand =&gt; one of (1,0,-1)
           -frame  =&gt; one of (-2, 1, 0, 1, -2)
           called w/o args: returns 'all'
</pre> <h3>Predicates</h3>
<p>Most based on a reading of the algorithm name with a configuration lookup.</p>
<dl> 
<dt><b>_has_sequence_data()</b></dt> 
 
<dt><b>_has_logical_length()</b></dt> 
 
<dt><b>_has_strand()</b></dt> 
 
<dt><b>_has_frame()</b></dt> 

</dl> <h2>Private Accessors</h2> <h3>_contig_intersection</h3>
<pre> Title   : _contig_intersection
 Usage   : $tiling-&gt;_contig_intersection($type)
 Function: Return the minimal set of $type coordinate intervals
           covered by the invocant's HSPs
 Returns : array of intervals (2-member arrayrefs; see MapTileUtils)
 Args    : scalar $type: one of 'query', 'hit', 'subject'
</pre> <h3>_reported_length</h3>
<pre> Title   : _reported_length
 Usage   : $tiling-&gt;_reported_length($type)
 Function: Get the total length of the seq $type
           for the invocant's hit object, as reported
           by (not calculated from) the input data file
 Returns : scalar int
 Args    : scalar $type: one of 'query', 'hit', 'subject'
 Note    : This is kludgy; the hit object does not currently
           maintain accessors for these values, but the 
           hsps possess these attributes. This is a wrapper
           that allows a consistent access method in the 
           MapTiling code.
 Note    : Since this number is based on a reported length,
           it is already a &quot;logical length&quot;.
</pre>
