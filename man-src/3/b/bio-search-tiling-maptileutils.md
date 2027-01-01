---
title: "Bio::Search::Tiling::MapTileUtils(3)"
name: "bio-search-tiling-maptileutils"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-search-tiling-maptileutils/"
description: "Bio::Search::Tiling::MapTileUtils – utilities for manipulating closed intervals for an HSP tiling algorithm"
---

<p>Bio::Search::Tiling::MapTileUtils – utilities for manipulating closed intervals for an HSP tiling algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>Not used directly.</code></pre><h2>DESCRIPTION</h2>
<p>Not used directly.</p> <h2>NOTE</h2>
<p>An &quot;interval&quot; in this module is defined as an arrayref &quot;[$a0, $a1]&quot;, where &quot;$a0, $a1&quot; are scalar numbers satisfying &quot;$a0 &lt;= $a1&quot;.</p> <h2>AUTHOR</h2>
<p>Mark A. Jensen - maj -at- fortinbras -dot- us</p> <h2>APPENDIX</h2> <h3>interval_tiling</h3>
<pre> Title   : interval_tiling()
 Usage   : @tiling = interval_tiling( \@array_of_intervals )
 Function: Find minimal set of intervals covering the input set
 Returns : array of arrayrefs of the form
  ( [$interval =&gt; [ @indices_of_collapsed_input_intervals ]], ...)
 Args    : arrayref of intervals
</pre> <h3>decompose_interval</h3>
<pre> Title   : decompose_interval
 Usage   : @decomposition = decompose_interval( \@overlappers )
 Function: Calculate the disjoint decomposition of a set of
           overlapping intervals, each annotated with a list of
           covering intervals
 Returns : array of arrayrefs of the form
           ( [[@interval] =&gt; [@indices_of_coverers]], ... )
 Args    : arrayref of intervals (arrayrefs like [$a0, $a1], with
 Note    : Each returned interval is associated with a list of indices of the
           original intervals that cover that decomposition component
           (scalar size of this list could be called the 'coverage coefficient')
 Note    : Coverage: each component of the decomp is completely contained
           in the input intervals that overlap it, by construction.
 Caveat  : This routine expects the members of @overlappers to overlap,
           but doesn't check this.
</pre> <h3>are_disjoint</h3>
<pre> Title   : are_disjoint
 Usage   : are_disjoint( [$a0, $a1], [$b0, $b1] )
 Function: Determine if two intervals are disjoint
 Returns : True if the intervals are disjoint, false if they overlap
 Args    : array of two intervals
</pre> <h3>min_covering_interval</h3>
<pre> Title   : min_covering_interval 
 Usage   : $interval = min_covering_interval( [$a0,$a1],[$b0,$b1] )
 Function: Determine the minimal covering interval for two intervals
 Returns : an interval
 Args    : two intervals
</pre> <h3>get_intervals_from_hsps</h3>
<pre> Title   : get_intervals_from_hsps
 Usage   : @intervals = get_intervals_from_hsps($type, @hsp_objects)
 Function: Return array of intervals of the form [ $start, $end ],
           from an array of hsp objects
 Returns : an array of intervals
 Args    : scalar $type, array of HSPI objects; where $type is one of 'hit',
           'subject', 'query'
</pre> <h3>_allowable_filters</h3>
<pre> Title   : _allowable_filters
 Usage   : _allowable_filters($Bio_Search_Hit_HitI, $type)
 Function: Return the HSP filters (strand, frame) allowed, 
           based on the reported algorithm
 Returns : String encoding allowable filters: 
           s = strand, f = frame
           Empty string if no filters allowed
           undef if algorithm unrecognized
 Args    : A Bio::Search::Hit::HitI object,
           scalar $type, one of 'hit', 'subject', 'query';
           default is 'query'
</pre> <h3>_set_attributes</h3>
<pre> Title   : _set_attributes
 Usage   : $tiling-&gt;_set_attributes()
 Function: Sets attributes for invocant
           that depend on algorithm name
 Returns : True on success
 Args    : none
 Note    : setting based on the configuration table
           %alg_lookup
</pre> <h3><b>containing_hsps()</b></h3>
<pre> Title   : containing_hsps
 Usage   : @hsps = containing_hsps($interval, @hsps_to_search)
 Function: Return a list of hsps whose coordinates completely contain the
           given $interval
 Returns : Array of HSP objects
 Args    : $interval : [$int1, $int2],
           array of HSP objects
</pre> <h3><b>covering_groups()</b></h3>
<pre> Title   : covering_groups
 Usage   : 
 Function: divide a list of **ordered,disjoint** intervals (as from a 
           coverage map) into a set of disjoint covering groups
 Returns : array of arrayrefs, each arrayref a covering set of 
           intervals
 Args    : array of intervals
</pre> <h3>matches_MT</h3>
<pre> Title   : matches_MT
 Usage   : $hsp-&gt;matches($type, $action, $start, $end)
 Purpose   : Get the total number of identical or conserved matches 
             in the query or sbjct sequence for the given HSP. Optionally can
             report data within a defined interval along the seq.
 Returns   : scalar int 
 Args      : 
 Comments  : Relies on seq_str('match') to get the string of alignment symbols
             between the query and sbjct lines which are used for determining
             the number of identical and conservative matches.
 Note      : Modeled on Bio::Search::HSP::HSPI::matches
</pre> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeatures
 Usage   :
 Function: Get the feature objects held by this feature holder.
           Features which are not top-level are subfeatures of one or
           more of the returned feature objects, which means that you
           must traverse the subfeature arrays of each top-level
           feature object in order to traverse all features associated
           with this sequence.
           Top-level features can be obtained by tag, specified in 
           the argument.
           Use get_all_SeqFeatures() if you want the feature tree
           flattened into one single array.
 Example :
 Returns : an array of Bio::SeqFeatureI implementing objects
 Args    : [optional] scalar string (feature tag)
</pre> <h3>feature_count</h3>
<pre> Title   : feature_count
 Usage   : $seq-&gt;feature_count()
 Function: Return the number of SeqFeatures attached to a sequence
 Returns : integer representing the number of SeqFeatures
 Args    : None
</pre> <h3>add_SeqFeature</h3>
<pre> Title   : add_SeqFeature
 Usage   : $seq-&gt;add_SeqFeature($feat);
           $seq-&gt;add_SeqFeature(@feat);
 Function: Adds the given feature object (or each of an array of feature
           objects to the feature array of this
           sequence. The object passed is required to implement the
           Bio::SeqFeatureI interface.
 Returns : 1 on success
 Args    : A Bio::SeqFeatureI implementing object, or an array of such objects.
</pre> <h3>remove_SeqFeatures</h3>
<pre> Title   : remove_SeqFeatures
 Usage   : $seq-&gt;remove_SeqFeatures();
 Function: Flushes all attached SeqFeatureI objects.
           To remove individual feature objects, delete those from the returned
           array and re-add the rest.
 Example :
 Returns : The array of Bio::SeqFeatureI objects removed from this seq.
 Args    : None
</pre>
