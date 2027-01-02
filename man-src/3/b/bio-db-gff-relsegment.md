---
title: "Bio::DB::GFF::RelSegment(3)"
name: "bio-db-gff-relsegment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-relsegment/"
description: "Bio::DB::GFF::RelSegment – Sequence segment with relative coordinate support"
---

<p>Bio::DB::GFF::RelSegment -- Sequence segment with relative coordinate support</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::DB::GFF.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::RelSegment is a stretch of sequence that can handle relative coordinate addressing. It inherits from Bio::DB::GFF::Segment, and is the base class for Bio::DB::GFF::Feature.</p>
<p>In addition to the source sequence, a relative segment has a &quot;reference sequence&quot;, which is used as the basis for its coordinate system. The reference sequence can be changed at will, allowing you freedom to change the &quot;frame of reference&quot; for features contained within the segment. For example, by setting a segment's reference sequence to the beginning of a gene, you can view all other features in gene-relative coordinates.</p>
<p>The reference sequence and the source sequence must be on the same physical stretch of DNA, naturally. However, they do not have to be on the same strand. The strandedness of the reference sequence determines whether coordinates increase to the right or the left.</p>
<p>Generally, you will not create or manipulate Bio::DB::GFF::RelSeg0ment objects directly, but use those that are returned by the Bio::DB::GFF module.</p> <h3>An Example</h3>
<p>To understand how relative coordinates work, consider the following example from the C. elegans database. First we create the appropriate GFF accessor object (the factory):</p>

<pre>   my $db = Bio::DB::GFF-&gt;new(-dsn =&gt; 'dbi:mysql:elegans',
                              -adaptor=&gt;'dbi:mysqlopt');
</pre>
<p>Now we fetch out a segment based on cosmid clone ZK909:</p>

<pre>  my $seg = $db-&gt;segment('ZK909');
</pre>
<p>If we call the segment's <b>refseq()</b> method, we see that the base of the coordinate system is the sequence &quot;ZK154&quot;, and that its start and stop positions are 1 and the length of the cosmid:</p>

<pre>  print $seg-&gt;refseq;
  =&gt; ZK909
  print $seg-&gt;start,' - ',$seg-&gt;stop;
  =&gt; 1 - 33782
</pre>
<p>As a convenience, the &quot;&quot; operator is overloaded in this class, to give the reference sequence, and start and stop positions:</p>

<pre>  print $seg;
  =&gt; ZK909:1,33782
</pre>
<p>Internally, Bio::DB::GFF::RelSegment has looked up the absolute coordinates of this segment and maintains the source sequence and the absolute coordinates relative to the source sequence. We can see this information using <b>sourceseq()</b> (inherited from Bio::DB::GFF::Segment) and the <b>abs_start()</b> and <b>abs_end()</b> methods:</p>

<pre>  print $seg-&gt;sourceseq;
  =&gt; CHROMOSOME_I
  print $seg-&gt;abs_start,' - ',$seg-&gt;abs_end;
  =&gt; 14839545 - 14873326
</pre>
<p>We can also put the segment into absolute mode, so that it behaves like Bio::DB::Segment, and always represents coordinates on the source sequence. This is done by passing a true value to the <b>absolute()</b> method:</p>

<pre>  $seq-&gt;absolute(1);
  print $seg;
  =&gt; CHROMOSOME_I:14839545,14873326
</pre>
<p>We can change the reference sequence at any time. One way is to call the segment's <b>ref()</b> method, giving it the ID (and optionally the class) of another landmark on the genome. For example, if we know that cosmid ZK337 is adjacent to ZK909, then we can view ZK909 in ZK337-relative coordinates:</p>

<pre>  $seg-&gt;refseq('ZK337');
  print $seg;
  =&gt; ZK337:-33670,111
</pre>
<p>We can call the segment's <b>features()</b> method in order to get the list of contigs that overlap this segment (in the C. elegans database, contigs have feature type &quot;Sequence:Link&quot;):</p>

<pre>  @links = $seg-&gt;features('Sequence:Link');
</pre>
<p>We can now set the reference sequence to the first of these contigs like so:</p>

<pre>  $seg-&gt;refseq($links[0]);
  print $seg;
  =&gt; Sequence:Link(LINK_Y95D11A):3997326,4031107
</pre> <h2>API</h2>
<p>The remainder of this document describes the API for Bio::DB::GFF::Segment.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $s = Bio::DB::GFF::RelSegment-&gt;new(@args)
 Function: create a new relative segment
 Returns : a new Bio::DB::GFF::RelSegment object
 Args    : see below
 Status  : Public
</pre>
<p>This method creates a new Bio::DB::GFF::RelSegment object. Generally this is called automatically by the Bio::DB::GFF module and derivatives.</p>
<p>This function uses a named-argument style:</p>

<pre> -factory      a Bio::DB::GFF::Adaptor to use for database access
 -seq          ID of the source sequence
 -class        class of the source sequence
 -start        start of the desired segment relative to source sequence
 -stop         stop of the desired segment relative to source sequence
 -ref          ID of the reference sequence
 -refclass     class of the reference sequence
 -offset       0-based offset from source sequence to start of segment
 -length       length of desired segment
 -absolute, -force_absolute
               use absolute coordinates, rather than coordinates relative
               to the start of self or the reference sequence
</pre>
<p>The -seq argument accepts the ID of any landmark in the database. The stored source sequence becomes whatever the GFF file indicates is the proper sequence for this landmark. A class of &quot;Sequence&quot; is assumed unless otherwise specified in the -class argument.</p>
<p>If the argument to -seq is a Bio::GFF::Featname object (such as returned by the <b>group()</b> method), then the class is taken from that.</p>
<p>The optional -start and -stop arguments specify the end points for the retrieved segment. For those who do not like 1-based indexing, -offset and -length are provided. If both -start/-stop and -offset/-length are provided, the latter overrides the former. Generally it is not a good idea to mix metaphors.</p>
<p>-ref and -refclass together indicate a sequence to be used for relative coordinates. If not provided, the source sequence indicated by -seq is used as the reference sequence. If the argument to -ref is a Bio::GFF::Featname object (such as returned by the <b>group()</b> method), then the class is taken from that.</p>
<p>-force_absolute should be used if you wish to skip the lookup of the absolute position of the source sequence that ordinarily occurs when you create a relative segment. In this case, the source sequence must be a sequence that has been specified as the &quot;source&quot; in the GFF file.</p> <h3>refseq</h3>
<pre> Title   : refseq
 Usage   : $ref = $s-&gt;refseq([$newseq] [,$newseqclass])
 Function: get/set reference sequence
 Returns : current reference sequence
 Args    : new reference sequence and class (optional)
 Status  : Public
</pre>
<p>This method will get or set the reference sequence. Called with no arguments, it returns the current reference sequence. Called with either a sequence ID and class, a Bio::DB::GFF::Segment object (or subclass) or a Bio::DB::GFF::Featname object, it will set the current reference sequence and return the previous one.</p>
<p>The method will generate an exception if you attempt to set the reference sequence to a sequence that isn't contained in the database, or one that has a different source sequence from the segment.</p> <h3>abs_low</h3>
<pre> Title   : abs_low
 Usage   : $s-&gt;abs_low
 Function: the absolute lowest coordinate of the segment
 Returns : an integer
 Args    : none
 Status  : Public
</pre>
<p>This is for GadFly compatibility, and returns the low coordinate in absolute coordinates;</p> <h3>abs_high</h3>
<pre> Title   : abs_high
 Usage   : $s-&gt;abs_high
 Function: the absolute highest coordinate of the segment
 Returns : an integer
 Args    : none
 Status  : Public
</pre>
<p>This is for GadFly compatibility, and returns the high coordinate in absolute coordinates;</p> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $s-&gt;asString
 Function: human-readable representation of the segment
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This method will return a human-readable representation of the segment. It is the overloaded method call for the &quot;&quot; operator.</p>
<p>Currently the format is:</p>

<pre>  refseq:start,stop
</pre> <h3>name</h3>
<pre> Title   : name
 Usage   : Alias for asString()
</pre> <h3>absolute</h3>
<pre> Title   : absolute
 Usage   : $abs = $s-&gt;absolute([$abs])
 Function: get/set absolute coordinates
 Returns : a boolean flag
 Args    : new setting for flag (optional)
 Status  : Public
</pre>
<p>Called with a boolean flag, this method controls whether to display relative coordinates (relative to the reference sequence) or absolute coordinates (relative to the source sequence). It will return the previous value of the setting.</p> <h3>features</h3>
<pre> Title   : features
 Usage   : @features = $s-&gt;features(@args)
 Function: get features that overlap this segment
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : see below
 Status  : Public
</pre>
<p>This method will find all features that overlap the segment and return a list of Bio::DB::GFF::Feature objects. The features will use coordinates relative to the reference sequence in effect at the time that <b>features()</b> was called.</p>
<p>The returned list can be limited to certain types of feature by filtering on their method and/or source. In addition, it is possible to obtain an iterator that will step through a large number of features sequentially.</p>
<p>Arguments can be provided positionally or using the named arguments format. In the former case, the arguments are a list of feature types in the format &quot;method:source&quot;. Either method or source can be omitted, in which case the missing component is treated as a wildcard. If no colon is present, then the type is treated as a method name. Multiple arguments are ORed together.</p>
<p>Examples:</p>

<pre> @f = $s-&gt;features('exon:curated');           # all curated exons
 @f = $s-&gt;features('exon:curated','intron');  # curated exons and all introns
 @f = $s-&gt;features('similarity:.*EST.*');     # all similarities
                                              # having something to do
                                              # with ESTs
</pre>
<p>The named parameter form gives you control over a few options:</p>

<pre>  -types      an array reference to type names in the format
              &quot;method:source&quot;
  -merge     Whether to apply aggregators to the generated features (default yes)
  -rare      Turn on an optimization suitable for a relatively rare feature type,
             where it will be faster to filter by feature type first
             and then by position, rather than vice versa.
  -attributes a hashref containing a set of attributes to match
  -range_type One of 'overlapping', 'contains', or 'contained_in'
  -iterator  Whether to return an iterator across the features.
  -binsize   A true value will create a set of artificial features whose
             start and stop positions indicate bins of the given size, and
             whose scores are the number of features in the bin.  The
             class and method of the feature will be set to &quot;bin&quot;,
             its source to &quot;method:source&quot;, and its group to &quot;bin:method:source&quot;.
             This is a handy way of generating histograms of feature density.
</pre>
<p>-merge is a boolean flag that controls whether the adaptor's aggregators wll be applied to the features returned by this method.</p>
<p>If -iterator is true, then the method returns a single scalar value consisting of a Bio::SeqIO object. You can call <b>next_seq()</b> repeatedly on this object to fetch each of the features in turn. If iterator is false or absent, then all the features are returned as a list.</p>
<p>The -attributes argument is a hashref containing one or more attributes to match against:</p>

<pre>  -attributes =&gt; { Gene =&gt; 'abc-1',
                   Note =&gt; 'confirmed' }
</pre>
<p>Attribute matching is simple string matching, and multiple attributes are ANDed together.</p> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeatures
 Usage   :
 Function: returns the top level sequence features
 Returns : L&lt;Bio::SeqFeatureI&gt; objects
 Args    : none
</pre>
<p>Segments do not ordinarily return any subfeatures.</p> <h3>feature_count</h3>
<pre> Title   : feature_count
 Usage   : $seq-&gt;feature_count()
 Function: Return the number of SeqFeatures attached to a sequence
 Returns : integer representing the number of SeqFeatures
 Args    : none
</pre>
<p>This method comes through extension of Bio::FeatureHolderI. See Bio::FeatureHolderI for more information.</p> <h3>get_feature_stream</h3>
<pre> Title   : features
 Usage   : $stream = $s-&gt;get_feature_stream(@args)
 Function: get a stream of features that overlap this segment
 Returns : a Bio::SeqIO::Stream-compliant stream
 Args    : see below
 Status  : Public
</pre>
<p>This is the same as <b>features()</b>, but returns a stream. Use like this:</p>

<pre> $stream = $s-&gt;get_feature_stream('exon');
 while (my $exon = $stream-&gt;next_seq) {
    print $exon-&gt;start,&quot;\n&quot;;
 }
</pre> <h3>get_seq_stream</h3>
<pre> Title   : get_seq_stream
 Usage   : $stream = $s-&gt;get_seq_stream(@args)
 Function: get a stream of features that overlap this segment
 Returns : a Bio::SeqIO::Stream-compliant stream
 Args    : see below
 Status  : Public
</pre>
<p>This is the same as <b>feature_stream()</b>, and is provided for Bioperl compatibility. Use like this:</p>

<pre> $stream = $s-&gt;get_seq_stream('exon');
 while (my $exon = $stream-&gt;next_seq) {
    print $exon-&gt;start,&quot;\n&quot;;
 }
</pre> <h3>overlapping_features</h3>
<pre> Title   : overlapping_features
 Usage   : @features = $s-&gt;overlapping_features(@args)
 Function: get features that overlap this segment
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : see features()
 Status  : Public
</pre>
<p>This is an alias for the <b>features()</b> method, and takes the same arguments.</p> <h3>contained_features</h3>
<pre> Title   : contained_features
 Usage   : @features = $s-&gt;contained_features(@args)
 Function: get features that are contained by this segment
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : see features()
 Status  : Public
</pre>
<p>This is identical in behavior to <b>features()</b> except that it returns only those features that are completely contained within the segment, rather than any that overlap.</p> <h3>contained_in</h3>
<pre> Title   : contained_in
 Usage   : @features = $s-&gt;contained_in(@args)
 Function: get features that contain this segment
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : see features()
 Status  : Public
</pre>
<p>This is identical in behavior to <b>features()</b> except that it returns only those features that completely contain the segment.</p> <h3>delete</h3>
<pre> Title   : delete
 Usage   : $db-&gt;delete(@args)
 Function: delete features
 Returns : count of features deleted -- if available
 Args    : numerous, see below
 Status  : public
</pre>
<p>This method deletes all features that overlap the specified region or are of a particular type. If no arguments are provided and the -force argument is true, then deletes ALL features.</p>
<p>Arguments:</p>

<pre> -type,-types  Either a single scalar type to be deleted, or an
               reference to an array of types.
 -range_type   Control the range type of the deletion.  One of &quot;overlaps&quot; (default)
               &quot;contains&quot; or &quot;contained_in&quot;
</pre>
<p>Examples:</p>

<pre>  $segment-&gt;delete(-type=&gt;['intron','repeat:repeatMasker']);  # remove all introns &amp; repeats
  $segment-&gt;delete(-type=&gt;['intron','repeat:repeatMasker']
                   -range_type =&gt; 'contains');                # remove all introns &amp; repeats
                                                              # strictly contained in segment
</pre>
<p>IMPORTANT NOTE: This method only deletes features. It does *NOT* delete the names of groups that contain the deleted features. Group IDs will be reused if you later load a feature with the same group name as one that was previously deleted.</p>
<p>NOTE ON FEATURE COUNTS: The DBI-based versions of this call return the result code from the SQL DELETE operation. Some dbd drivers return the count of rows deleted, while others return 0E0. Caveat emptor.</p> <h3>_process_feature_args</h3>
<pre> Title   : _process_feature_args
 Usage   : @args = $s-&gt;_process_feature_args(@args)
 Function: preprocess arguments passed to features, 
           contained_features, and overlapping_features
 Returns : a list of parsed arguents
 Args    : see feature()
 Status  : Internal
</pre>
<p>This is an internal method that is used to check and format the arguments to <b>features()</b> before passing them on to the adaptor.</p> <h3>types</h3>
<pre> Title   : types
 Usage   : @types = $s-&gt;types([-enumerate=&gt;1])
 Function: list feature types that overlap this segment
 Returns : a list of Bio::DB::GFF::Typename objects or a hash
 Args    : see below
 Status  : Public
</pre>
<p>The <b>types()</b> method will return a list of Bio::DB::GFF::Typename objects, each corresponding to a feature that overlaps the segment. If the optional -enumerate parameter is set to a true value, then the method will return a hash in which the keys are the type names and the values are the number of times a feature of that type is present on the segment. For example:</p>

<pre>  %count = $s-&gt;types(-enumerate=&gt;1);
</pre> <h2>Internal Methods</h2>
<p>The following are internal methods and should not be called directly.</p> <h3>new_from_segment</h3>
<pre> Title   : new_from_segment
 Usage   : $s = $segment-&gt;new_from_segment(@args)
 Function: create a new relative segment
 Returns : a new Bio::DB::GFF::RelSegment object
 Args    : see below
 Status  : Internal
</pre>
<p>This constructor is used internally by the <b>subseq()</b> method. It forces the new segment into the Bio::DB::GFF::RelSegment package, regardless of the package that it is called from. This causes subclass-specfic information, such as feature types, to be dropped when a subsequence is created.</p> <h3>_abs2rel</h3>
<pre> Title   : _abs2rel
 Usage   : @coords = $s-&gt;_abs2rel(@coords)
 Function: convert absolute coordinates into relative coordinates
 Returns : a list of relative coordinates
 Args    : a list of absolute coordinates
 Status  : Internal
</pre>
<p>This is used internally to map from absolute to relative coordinates. It does not take the offset of the reference sequence into account, so please use <b>abs2rel()</b> instead.</p> <h3>rel2abs</h3>
<pre> Title   : rel2abs
 Usage   : @coords = $s-&gt;rel2abs(@coords)
 Function: convert relative coordinates into absolute coordinates
 Returns : a list of absolute coordinates
 Args    : a list of relative coordinates
 Status  : Public
</pre>
<p>This function takes a list of positions in relative coordinates to the segment, and converts them into absolute coordinates.</p> <h3>abs2rel</h3>
<pre> Title   : abs2rel
 Usage   : @rel_coords = $s-&gt;abs2rel(@abs_coords)
 Function: convert absolute coordinates into relative coordinates
 Returns : a list of relative coordinates
 Args    : a list of absolute coordinates
 Status  : Public
</pre>
<p>This function takes a list of positions in absolute coordinates and returns a list expressed in relative coordinates.</p> <h3>Bio::RangeI Methods</h3>
<p>The following Bio::RangeI methods are supported:</p>
<p><b>overlaps()</b>, <b>contains()</b>, <b>equals()</b>,<b>intersection()</b>,<b>union()</b>,<b>overlap_extent()</b></p> <h2>BUGS</h2>
<p>Schemas need some work.</p> <h2>SEE ALSO</h2>
<p>bioperl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
