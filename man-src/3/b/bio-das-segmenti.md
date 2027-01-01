---
title: "Bio::Das::SegmentI(3)"
name: "bio-das-segmenti"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-das-segmenti/"
description: "Bio::Das::SegmentI – DAS-style access to a feature database"
---

<p>Bio::Das::SegmentI – DAS-style access to a feature database</p> <h2>SYNOPSIS</h2>
<pre><code>  # Get a Bio::Das::SegmentI object from a Bio::DasI database...
  $segment = $das-&gt;segment(-name=&gt;'Landmark',
                           -start=&gt;$start,
                           -end =&gt; $end);
  @features = $segment-&gt;overlapping_features(-type=&gt;['type1','type2']);
  # each feature is a Bio::SeqFeatureI-compliant object
  @features = $segment-&gt;contained_features(-type=&gt;['type1','type2']);
  @features = $segment-&gt;contained_in(-type=&gt;['type1','type2']);
  $stream = $segment-&gt;get_feature_stream(-type=&gt;['type1','type2','type3'];
  while (my $feature = $stream-&gt;next_seq) {
     # do something with feature
  }
  $count = $segment-&gt;features_callback(-type=&gt;['type1','type2','type3'],
                                       -callback =&gt; sub { ... { }
                                       );</code></pre><h2>DESCRIPTION</h2>
<p>Bio::Das::SegmentI is a simplified alternative interface to sequence annotation databases used by the distributed annotation system. In this scheme, the genome is represented as a series of landmarks. Each Bio::Das::SegmentI object (&quot;segment&quot;) corresponds to a genomic region defined by a landmark and a start and end position relative to that landmark. A segment is created using the Bio::DasI <b>segment()</b> method.</p>
<p>Features can be filtered by the following attributes:</p>

<pre>  1) their location relative to the segment (whether overlapping,
          contained within, or completely containing)
  2) their type
  3) other attributes using tag/value semantics
</pre>
<p>Access to the feature list uses three distinct APIs:</p>

<pre>  1) fetching entire list of features at a time
  2) fetching an iterator across features
  3) a callback
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bio.perl.org
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Lincoln Stein</h2>
<p>Email lstein@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>seq_id</h3>
<pre> Title   : seq_id
 Usage   : $ref = $s-&gt;seq_id
 Function: return the ID of the landmark
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>display_name</h3>
<pre> Title   : seq_name
 Usage   : $ref = $s-&gt;seq_name
 Function: return the human-readable name for the landmark
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This defaults to the same as seq_id.</p> <h3>start</h3>
<pre> Title   : start
 Usage   : $s-&gt;start
 Function: start of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>This is a read-only accessor for the start of the segment. Alias to <b>low()</b> for Gadfly compatibility.</p> <h3>end</h3>
<pre> Title   : end
 Usage   : $s-&gt;end
 Function: end of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>This is a read-only accessor for the end of the segment. Alias to <b>high()</b> for Gadfly compatibility.</p> <h3>length</h3>
<pre> Title   : length
 Usage   : $s-&gt;length
 Function: length of segment
 Returns : integer
 Args    : none
 Status  : Public
</pre>
<p>Returns the length of the segment. Always a positive number.</p> <h3>seq</h3>
<pre> Title   : seq
 Usage   : $s-&gt;seq
 Function: get the sequence string for this segment
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>Returns the sequence for this segment as a simple string.</p> <h3>ref</h3>
<pre> Title   : ref
 Usage   : $ref = $s-&gt;ref([$newlandmark])
 Function: get/set the reference landmark for addressing
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This method is used to examine/change the reference landmark used to establish the coordinate system. By default, the landmark cannot be changed and therefore this has the same effect as <b>seq_id()</b>. The new landmark might be an ID, or another Das::SegmentI object.</p> <h3>absolute</h3>
<pre> Title   : absolute
 Usage   : $s-&gt;absolute([$new_value])
 Function: get/set absolute addressing mode
 Returns : flag
 Args    : new flag (optional)
 Status  : Public
</pre>
<p>Turn on and off absolute-addressing mode. In absolute addressing mode, coordinates are relative to some underlying &quot;top level&quot; coordinate system (such as a chromosome). <b>ref()</b> returns the identity of the top level landmark, and <b>start()</b> and <b>end()</b> return locations relative to that landmark. In relative addressing mode, coordinates are relative to the landmark sequence specified at the time of segment creation or later modified by the <b>ref()</b> method.</p>
<p>The default is to return false and to do nothing in response to attempts to set absolute addressing mode.</p> <h3>features</h3>
<pre> Title   : features
 Usage   : @features = $s-&gt;features(@args)
 Function: get features that overlap this segment
 Returns : a list of Bio::SeqFeatureI objects
 Args    : see below
 Status  : Public
</pre>
<p>This method will find all features that intersect the segment in a variety of ways and return a list of Bio::SeqFeatureI objects. The feature locations will use coordinates relative to the reference sequence in effect at the time that <b>features()</b> was called.</p>
<p>The returned list can be limited to certain types, attributes or range intersection modes. Types of range intersection are one of:</p>

<pre>   &quot;overlaps&quot;      the default
   &quot;contains&quot;      return features completely contained within the segment
   &quot;contained_in&quot;  return features that completely contain the segment
</pre>
<p>Two types of argument lists are accepted. In the positional argument form, the arguments are treated as a list of feature types. In the named parameter form, the arguments are a series of -name=&gt;value pairs.</p>

<pre>  Argument    Description
  --------   ------------
  -types      An array reference to type names in the format
              &quot;method:source&quot;
  -attributes A hashref containing a set of attributes to match
  -rangetype  One of &quot;overlaps&quot;, &quot;contains&quot;, or &quot;contained_in&quot;.
  -iterator   Return an iterator across the features.
  -callback   A callback to invoke on each feature
</pre>
<p>The -attributes argument is a hashref containing one or more attributes to match against:</p>

<pre>  -attributes =&gt; { Gene =&gt; 'abc-1',
                   Note =&gt; 'confirmed' }
</pre>
<p>Attribute matching is simple string matching, and multiple attributes are ANDed together. More complex filtering can be performed using the -callback option (see below).</p>
<p>If -iterator is true, then the method returns an object reference that implements the <b>next_seq()</b> method. Each call to <b>next_seq()</b> returns a new Bio::SeqFeatureI object.</p>
<p>If -callback is passed a code reference, the code reference will be invoked on each feature returned. The code will be passed two arguments consisting of the current feature and the segment object itself, and must return a true value. If the code returns a false value, feature retrieval will be aborted.</p>
<p>-callback and -iterator are mutually exclusive options. If -iterator is defined, then -callback is ignored.</p>
<p>NOTE: the following methods all build on top of <b>features()</b>, and do not need to be explicitly implemented.</p>

<pre>    overlapping_features()
    contained_features()
    contained_in()
    get_feature_stream()
</pre> <h3>overlapping_features</h3>
<pre> Title   : overlapping_features
 Usage   : @features = $s-&gt;overlapping_features(@args)
 Function: get features that overlap this segment
 Returns : a list of Bio::SeqFeatureI objects
 Args    : see below
 Status  : Public
</pre>
<p>This method is identical to <b>features()</b> except that it defaults to finding overlapping features.</p> <h3>contained_features</h3>
<pre> Title   : contained_features
 Usage   : @features = $s-&gt;contained_features(@args)
 Function: get features that are contained in this segment
 Returns : a list of Bio::SeqFeatureI objects
 Args    : see below
 Status  : Public
</pre>
<p>This method is identical to <b>features()</b> except that it defaults to a range type of 'contained'.</p> <h3>contained_in</h3>
<pre> Title   : contained_in
 Usage   : @features = $s-&gt;contained_in(@args)
 Function: get features that contain this segment
 Returns : a list of Bio::SeqFeatureI objects
 Args    : see below
 Status  : Public
</pre>
<p>This method is identical to <b>features()</b> except that it defaults to a range type of 'contained_in'.</p> <h3>get_feature_stream</h3>
<pre> Title   : get_feature_stream
 Usage   : $iterator = $s-&gt;get_feature_stream(@args)
 Function: get an iterator across the segment
 Returns : an object that implements next_seq()
 Args    : see below
 Status  : Public
</pre>
<p>This method is identical to <b>features()</b> except that it always generates an iterator.</p>
<p>NOTE: This is defined in the interface in terms of <b>features()</b>. You do not have to implement it.</p> <h3>factory</h3>
<pre> Title   : factory
 Usage   : $factory = $s-&gt;factory
 Function: return the segment factory
 Returns : a Bio::DasI object
 Args    : see below
 Status  : Public
</pre>
<p>This method returns a Bio::DasI object that can be used to fetch more segments. This is typically the Bio::DasI object from which the segment was originally generated.</p> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : $tag = $s-&gt;primary_tag
 Function: identifies the segment as type &quot;DasSegment&quot;
 Returns : a string named &quot;DasSegment&quot;
 Args    : none
 Status  : Public, but see below
</pre>
<p>This method provides Bio::Das::Segment objects with a <b>primary_tag()</b> field that identifies them as being of type &quot;DasSegment&quot;. This allows the Bio::Graphics engine to render segments just like a feature in order nis way useful.</p>
<p>This does not need to be implemented. It is defined by the interface.</p> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $strand = $s-&gt;strand
 Function: identifies the segment strand as 0
 Returns : the number 0
 Args    : none
 Status  : Public, but see below
</pre>
<p>This method provides Bio::Das::Segment objects with a <b>strand()</b> field that identifies it as being strandless. This allows the Bio::Graphics engine to render segments just like a feature in order nis way useful.</p>
<p>This does not need to be implemented. It is defined by the interface.</p>
