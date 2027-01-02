---
title: "Bio::DB::GFF::Feature(3)"
name: "bio-db-gff-feature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-gff-feature/"
description: "Bio::DB::GFF::Feature – A relative segment identified by a feature type"
---

<p>Bio::DB::GFF::Feature -- A relative segment identified by a feature type</p> <h2>SYNOPSIS</h2>
<pre><code>See Bio::DB::GFF.</code></pre><h2>DESCRIPTION</h2>
<p>Bio::DB::GFF::Feature is a stretch of sequence that corresponding to a single annotation in a GFF database. It inherits from Bio::DB::GFF::RelSegment, and so has all the support for relative addressing of this class and its ancestors. It also inherits from Bio::SeqFeatureI and so has the familiar <b>start()</b>, <b>stop()</b>, <b>primary_tag()</b> and <b>location()</b> methods (it implements Bio::LocationI too, if needed).</p>
<p>Bio::DB::GFF::Feature adds new methods to retrieve the annotation type, group, and other GFF attributes. Annotation types are represented by Bio::DB::GFF::Typename objects, a simple class that has two methods called <b>method()</b> and <b>source()</b>. These correspond to the method and source fields of a GFF file.</p>
<p>Annotation groups serve the dual purpose of giving the annotation a human-readable name, and providing higher-order groupings of subfeatures into features. The groups returned by this module are objects of the Bio::DB::GFF::Featname class.</p>
<p>Bio::DB::GFF::Feature inherits from and implements the abstract methods of Bio::SeqFeatureI, allowing it to interoperate with other Bioperl modules.</p>
<p>Generally, you will not create or manipulate Bio::DB::GFF::Feature objects directly, but use those that are returned by the Bio::DB::GFF::RelSegment-&gt;<b>features()</b> method.</p> <h3>Important note about <b>start()</b> vs <b>end()</b></h3>
<p>If features are derived from segments that use relative addressing (which is the default), then <b>start()</b> will be less than <b>end()</b> if the feature is on the opposite strand from the reference sequence. This breaks Bio::SeqI compliance, but is necessary to avoid having the real genomic locations designated by <b>start()</b> and <b>end()</b> swap places when changing reference points.</p>
<p>To avoid this behavior, call $segment-&gt;<b>absolute</b>(1) before fetching features from it. This will force everything into absolute coordinates.</p>
<p>For example:</p>

<pre> my $segment = $db-&gt;segment('CHROMOSOME_I');
 $segment-&gt;absolute(1);
 my @features = $segment-&gt;features('transcript');
</pre> <h2>API</h2>
<p>The remainder of this document describes the public and private methods implemented by this module.</p> <h3>new_from_parent</h3>
<pre> Title   : new_from_parent
 Usage   : $f = Bio::DB::GFF::Feature-&gt;new_from_parent(@args);
 Function: create a new feature object
 Returns : new Bio::DB::GFF::Feature object
 Args    : see below
 Status  : Internal
</pre>
<p>This method is called by Bio::DB::GFF to create a new feature using information obtained from the GFF database. It is one of two similar constructors. This one is called when the feature is generated from a RelSegment object, and should inherit the coordinate system of that object.</p>
<p>The 13 arguments are positional (sorry):</p>

<pre>  $parent       a Bio::DB::GFF::RelSegment object (or descendent)
  $start        start of this feature
  $stop         stop of this feature
  $method       this feature's GFF method
  $source       this feature's GFF source
  $score               this feature's score
  $fstrand      this feature's strand (relative to the source
                      sequence, which has its own strandedness!)
  $phase        this feature's phase
  $group        this feature's group (a Bio::DB::GFF::Featname object)
  $db_id        this feature's internal database ID
  $group_id     this feature's internal group database ID
  $tstart       this feature's target start
  $tstop        this feature's target stop
</pre>
<p>tstart and tstop are not used for anything at the moment, since the information is embedded in the group object.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $f = Bio::DB::GFF::Feature-&gt;new(@args);
 Function: create a new feature object
 Returns : new Bio::DB::GFF::Feature object
 Args    : see below
 Status  : Internal
</pre>
<p>This method is called by Bio::DB::GFF to create a new feature using information obtained from the GFF database. It is one of two similar constructors. This one is called when the feature is generated without reference to a RelSegment object, and should therefore use its default coordinate system (relative to itself).</p>
<p>The 11 arguments are positional:</p>

<pre>  $factory      a Bio::DB::GFF adaptor object (or descendent)
  $srcseq       the source sequence
  $start        start of this feature
  $stop         stop of this feature
  $method       this feature's GFF method
  $source       this feature's GFF source
  $score               this feature's score
  $fstrand      this feature's strand (relative to the source
                      sequence, which has its own strandedness!)
  $phase        this feature's phase
  $group        this feature's group
  $db_id        this feature's internal database ID
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $type = $f-&gt;type([$newtype])
 Function: get or set the feature type
 Returns : a Bio::DB::GFF::Typename object
 Args    : a new Typename object (optional)
 Status  : Public
</pre>
<p>This method gets or sets the type of the feature. The type is a Bio::DB::GFF::Typename object, which encapsulates the feature method and source.</p>
<p>The <b>method()</b> and <b>source()</b> methods described next provide shortcuts to the individual fields of the type.</p> <h3>method</h3>
<pre> Title   : method
 Usage   : $method = $f-&gt;method([$newmethod])
 Function: get or set the feature method
 Returns : a string
 Args    : a new method (optional)
 Status  : Public
</pre>
<p>This method gets or sets the feature method. It is a convenience feature that delegates the task to the feature's type object.</p> <h3>source</h3>
<pre> Title   : source
 Usage   : $source = $f-&gt;source([$newsource])
 Function: get or set the feature source
 Returns : a string
 Args    : a new source (optional)
 Status  : Public
</pre>
<p>This method gets or sets the feature source. It is a convenience feature that delegates the task to the feature's type object.</p> <h3>score</h3>
<pre> Title   : score
 Usage   : $score = $f-&gt;score([$newscore])
 Function: get or set the feature score
 Returns : a string
 Args    : a new score (optional)
 Status  : Public
</pre>
<p>This method gets or sets the feature score.</p> <h3>phase</h3>
<pre> Title   : phase
 Usage   : $phase = $f-&gt;phase([$phase])
 Function: get or set the feature phase
 Returns : a string
 Args    : a new phase (optional)
 Status  : Public
</pre>
<p>This method gets or sets the feature phase.</p> <h3>strand</h3>
<pre> Title   : strand
 Usage   : $strand = $f-&gt;strand
 Function: get the feature strand
 Returns : +1, 0 -1
 Args    : none
 Status  : Public
</pre>
<p>Returns the strand of the feature. Unlike the other methods, the strand cannot be changed once the object is created (due to coordinate considerations).</p> <h3>group</h3>
<pre> Title   : group
 Usage   : $group = $f-&gt;group([$new_group])
 Function: get or set the feature group
 Returns : a Bio::DB::GFF::Featname object
 Args    : a new group (optional)
 Status  : Public
</pre>
<p>This method gets or sets the feature group. The group is a Bio::DB::GFF::Featname object, which has an ID and a class.</p> <h3>display_id</h3>
<pre> Title   : display_id
 Usage   : $display_id = $f-&gt;display_id([$display_id])
 Function: get or set the feature display id
 Returns : a Bio::DB::GFF::Featname object
 Args    : a new display_id (optional)
 Status  : Public
</pre>
<p>This method is an alias for <b>group()</b>. It is provided for Bio::SeqFeatureI compatibility.</p> <h3>info</h3>
<pre> Title   : info
 Usage   : $info = $f-&gt;info([$new_info])
 Function: get or set the feature group
 Returns : a Bio::DB::GFF::Featname object
 Args    : a new group (optional)
 Status  : Public
</pre>
<p>This method is an alias for <b>group()</b>. It is provided for AcePerl compatibility.</p> <h3>target</h3>
<pre> Title   : target
 Usage   : $target = $f-&gt;target([$new_target])
 Function: get or set the feature target
 Returns : a Bio::DB::GFF::Homol object
 Args    : a new group (optional)
 Status  : Public
</pre>
<p>This method works like <b>group()</b>, but only returns the group if it implements the <b>start()</b> method. This is typical for similarity/assembly features, where the target encodes the start and stop location of the alignment.</p>
<p>The returned object is of type Bio::DB::GFF::Homol, which is a subclass of Bio::DB::GFF::Segment.</p> <h3>flatten_target</h3>
<pre> Title   : flatten_target
 Usage   : $target = $f-&gt;flatten_target($f-&gt;target)
 Function: flatten a target object
 Returns : a string (GFF2), an array [GFF2.5] or an array ref [GFF3]
 Args    : a target object (required), GFF version (optional) 
 Status  : Public
</pre>
<p>This method flattens a target object into text for GFF dumping. If a second argument is provided, version-specific vocabulary is used for the flattened target.</p> <h3>hit</h3>
<pre> Title   : hit
 Usage   : $hit = $f-&gt;hit([$new_hit])
 Function: get or set the feature hit
 Returns : a Bio::DB::GFF::Featname object
 Args    : a new group (optional)
 Status  : Public
</pre>
<p>This is the same as <b>target()</b>, for compatibility with Bio::SeqFeature::SimilarityPair.</p> <h3>id</h3>
<pre> Title   : id
 Usage   : $id = $f-&gt;id
 Function: get the feature ID
 Returns : a database identifier
 Args    : none
 Status  : Public
</pre>
<p>This method retrieves the database identifier for the feature. It cannot be changed.</p> <h3>group_id</h3>
<pre> Title   : group_id
 Usage   : $id = $f-&gt;group_id
 Function: get the feature ID
 Returns : a database identifier
 Args    : none
 Status  : Public
</pre>
<p>This method retrieves the database group identifier for the feature. It cannot be changed. Often the group identifier is more useful than the feature identifier, since it is used to refer to a complex object containing subparts.</p> <h3>clone</h3>
<pre> Title   : clone
 Usage   : $feature = $f-&gt;clone
 Function: make a copy of the feature
 Returns : a new Bio::DB::GFF::Feature object
 Args    : none
 Status  : Public
</pre>
<p>This method returns a copy of the feature.</p> <h3>compound</h3>
<pre> Title   : compound
 Usage   : $flag = $f-&gt;compound([$newflag])
 Function: get or set the compound flag
 Returns : a boolean
 Args    : a new flag (optional)
 Status  : Public
</pre>
<p>This method gets or sets a flag indicated that the feature is not a primary one from the database, but the result of aggregation.</p> <h3>sub_SeqFeature</h3>
<pre> Title   : sub_SeqFeature
 Usage   : @feat = $feature-&gt;sub_SeqFeature([$method])
 Function: get subfeatures
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : a feature method (optional)
 Status  : Public
</pre>
<p>This method returns a list of any subfeatures that belong to the main feature. For those features that contain heterogeneous subfeatures, you can retrieve a subset of the subfeatures by providing a method name to filter on.</p>
<p>This method may also be called as <b>segments()</b> or <b>get_SeqFeatures()</b>.</p> <h3>add_subfeature</h3>
<pre> Title   : add_subfeature
 Usage   : $feature-&gt;add_subfeature($feature)
 Function: add a subfeature to the feature
 Returns : nothing
 Args    : a Bio::DB::GFF::Feature object
 Status  : Public
</pre>
<p>This method adds a new subfeature to the object. It is used internally by aggregators, but is available for public use as well.</p> <h3>attach_seq</h3>
<pre> Title   : attach_seq
 Usage   : $sf-&gt;attach_seq($seq)
 Function: Attaches a Bio::Seq object to this feature. This
           Bio::Seq object is for the *entire* sequence: ie
           from 1 to 10000
 Example :
 Returns : TRUE on success
 Args    : a Bio::PrimarySeqI compliant object
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : my $location = $seqfeature-&gt;location()
 Function: returns a location object suitable for identifying location 
           of feature on sequence or parent feature  
 Returns : Bio::LocationI object
 Args    : none
</pre> <h3>entire_seq</h3>
<pre> Title   : entire_seq
 Usage   : $whole_seq = $sf-&gt;entire_seq()
 Function: gives the entire sequence that this seqfeature is attached to
 Example :
 Returns : a Bio::PrimarySeqI compliant object, or undef if there is no
           sequence attached
 Args    : none
</pre> <h3>merged_segments</h3>
<pre> Title   : merged_segments
 Usage   : @segs = $feature-&gt;merged_segments([$method])
 Function: get merged subfeatures
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : a feature method (optional)
 Status  : Public
</pre>
<p>This method acts like sub_SeqFeature, except that it merges overlapping segments of the same time into contiguous features. For those features that contain heterogeneous subfeatures, you can retrieve a subset of the subfeatures by providing a method name to filter on.</p>
<p>A side-effect of this method is that the features are returned in sorted order by their start tposition.</p> <h3>sub_types</h3>
<pre> Title   : sub_types
 Usage   : @methods = $feature-&gt;sub_types
 Function: get methods of all sub-seqfeatures
 Returns : a list of method names
 Args    : none
 Status  : Public
</pre>
<p>For those features that contain subfeatures, this method will return a unique list of method names of those subfeatures, suitable for use with <b>sub_SeqFeature()</b>.</p> <h3>attributes</h3>
<pre> Title   : attributes
 Usage   : @attributes = $feature-&gt;attributes($name)
 Function: get the &quot;attributes&quot; on a particular feature
 Returns : an array of string
 Args    : feature ID
 Status  : public
</pre>
<p>Some GFF version 2 files use the groups column to store a series of attribute/value pairs. In this interpretation of GFF, the first such pair is treated as the primary group for the feature; subsequent pairs are treated as attributes. Two attributes have special meaning: &quot;Note&quot; is for backward compatibility and is used for unstructured text remarks. &quot;Alias&quot; is considered as a synonym for the feature name.</p>

<pre> @gene_names = $feature-&gt;attributes('Gene');
 @aliases    = $feature-&gt;attributes('Alias');
</pre>
<p>If no name is provided, then <b>attributes()</b> returns a flattened hash, of attribute=&gt;value pairs. This lets you do:</p>

<pre>  %attributes = $db-&gt;attributes;
</pre> <h3>notes</h3>
<pre> Title   : notes
 Usage   : @notes = $feature-&gt;notes
 Function: get the &quot;notes&quot; on a particular feature
 Returns : an array of string
 Args    : feature ID
 Status  : public
</pre>
<p>Some GFF version 2 files use the groups column to store various notes and remarks. Adaptors can elect to store the notes in the database, or just ignore them. For those adaptors that store the notes, the <b>notes()</b> method will return them as a list.</p> <h3>aliases</h3>
<pre> Title   : aliases
 Usage   : @aliases = $feature-&gt;aliases
 Function: get the &quot;aliases&quot; on a particular feature
 Returns : an array of string
 Args    : feature ID
 Status  : public
</pre>
<p>This method will return a list of attributes of type 'Alias'.</p> <h3>Autogenerated Methods</h3>
<pre> Title   : AUTOLOAD
 Usage   : @subfeat = $feature-&gt;Method
 Function: Return subfeatures using autogenerated methods
 Returns : a list of Bio::DB::GFF::Feature objects
 Args    : none
 Status  : Public
</pre>
<p>Any method that begins with an initial capital letter will be passed to AUTOLOAD and treated as a call to sub_SeqFeature with the method name used as the method argument. For instance, this call:</p>

<pre>  @exons = $feature-&gt;Exon;
</pre>
<p>is equivalent to this call:</p>

<pre>  @exons = $feature-&gt;sub_SeqFeature('exon');
</pre> <h3>SeqFeatureI methods</h3>
<p>The following Bio::SeqFeatureI methods are implemented:</p>
<p><b>primary_tag()</b>, <b>source_tag()</b>, <b>all_tags()</b>, <b>has_tag()</b>, <b>each_tag_value()</b> [renamed <b>get_tag_values()</b>].</p> <h3>adjust_bounds</h3>
<pre> Title   : adjust_bounds
 Usage   : $feature-&gt;adjust_bounds
 Function: adjust the bounds of a feature
 Returns : ($start,$stop,$strand)
 Args    : none
 Status  : Public
</pre>
<p>This method adjusts the boundaries of the feature to enclose all its subfeatures. It returns the new start, stop and strand of the enclosing feature.</p> <h3>sort_features</h3>
<pre> Title   : sort_features
 Usage   : $feature-&gt;sort_features
 Function: sort features
 Returns : nothing
 Args    : none
 Status  : Public
</pre>
<p>This method sorts subfeatures in ascending order by their start position. For reverse strand features, it sorts subfeatures in descending order. After this is called sub_SeqFeature will return the features in order.</p>
<p>This method is called internally by <b>merged_segments()</b>.</p> <h3>asString</h3>
<pre> Title   : asString
 Usage   : $string = $feature-&gt;asString
 Function: return human-readabled representation of feature
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>This method returns a human-readable representation of the feature and is called by the overloaded &quot;&quot; operator.</p> <h3>gff_string</h3>
<pre> Title   : gff_string
 Usage   : $string = $feature-&gt;gff_string
 Function: return GFF2 of GFF2.5 representation of feature
 Returns : a string
 Args    : none
 Status  : Public
</pre> <h3>gff3_string</h3>
<pre> Title   : gff3_string
 Usage   : $string = $feature-&gt;gff3_string([$recurse])
 Function: return GFF3 representation of feature
 Returns : a string
 Args    : An optional flag, which if true, will cause the feature to recurse over
           subfeatures.
 Status  : Public
</pre> <h3>version</h3>
<pre> Title   : version
 Usage   : $feature-&gt;version()
 Function: get/set the GFF version to be returned by gff_string
 Returns : the GFF version (default is 2)
 Args    : the GFF version (2, 2.5 of 3)
 Status  : Public
</pre> <h3><b>cmap_link()</b></h3>
<pre> Title   : cmap_link
 Usage   : $link = $feature-&gt;cmap_link
 Function: returns a URL link to the corresponding feature in cmap
 Returns : a string
 Args    : none
 Status  : Public
</pre>
<p>If integrated cmap/gbrowse installation, it returns a link to the map otherwise it returns a link to a feature search on the feature name. See the cmap documentation for more information.</p>
<p>This function is intended primarily to be used in gbrowse conf files. For example:</p>

<pre>  link       = sub {my $self = shift; return $self-&gt;cmap_viewer_link(data_source);}
</pre> <h2>A Note About Similarities</h2>
<p>The current default aggregator for GFF &quot;similarity&quot; features creates a composite Bio::DB::GFF::Feature object of type &quot;gapped_alignment&quot;. The <b>target()</b> method for the feature as a whole will return a RelSegment object that is as long as the extremes of the similarity hit target, but will not necessarily be the same length as the query sequence. The length of each &quot;similarity&quot; subfeature will be exactly the same length as its <b>target()</b>. These subfeatures are essentially the HSPs of the match.</p>
<p>The following illustrates this:</p>

<pre>  @similarities = $segment-&gt;feature('similarity:BLASTN');
  $sim          = $similarities[0];
  print $sim-&gt;type;        # yields &quot;gapped_similarity:BLASTN&quot;
  $query_length  = $sim-&gt;length;
  $target_length = $sim-&gt;target-&gt;length;  # $query_length != $target_length
  @matches = $sim-&gt;Similarity;   # use autogenerated method
  $query1_length  = $matches[0]-&gt;length;
  $target1_length = $matches[0]-&gt;target-&gt;length; # $query1_length == $target1_length
</pre>
<p>If you merge segments by calling <b>merged_segments()</b>, then the length of the query sequence segments will no longer necessarily equal the length of the targets, because the alignment information will have been lost. Nevertheless, the targets are adjusted so that the first and last base pairs of the query match the first and last base pairs of the target.</p> <h2>BUGS</h2>
<p>This module is still under development.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::GFF, Bio::DB::RelSegment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2001 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
