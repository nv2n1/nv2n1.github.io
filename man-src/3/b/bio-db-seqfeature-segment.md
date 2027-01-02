---
title: "Bio::DB::SeqFeature::Segment(3)"
name: "bio-db-seqfeature-segment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-segment/"
description: "Bio::DB::SeqFeature::Segment – Location-based access to genome annotation data"
---

<p>Bio::DB::SeqFeature::Segment -- Location-based access to genome annotation data</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::SeqFeature::Store;
 # Open the sequence database
 my $db      = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'DBI::mysql',
                                                -dsn     =&gt; 'dbi:mysql:test');
 my $segment  = $db-&gt;segment('Chr1',5000=&gt;6000);
 my @features = $segment-&gt;features('mRNA','match');</code></pre><h2>DESCRIPTION</h2>
<p>The segment object simplifies access to Bio::DB::SeqFeature store by acting as a placeholder for a region of the genome. You can replace this statement:</p>

<pre> @features = $db-&gt;features(-seq_id=&gt;'Chr1',
                           -start=&gt;5000,
                           -end=&gt;6000,
                           -types=&gt;['mRNA','match','repeat_region']);
</pre>
<p>with these statements:</p>

<pre> $segment = $db-&gt;segment('Chr1',5000=&gt;6000);
 @features = $segment-&gt;features('mRNA','match','repeat_region');
</pre>
<p>You can also initialize a segment from an existing SeqFeature object. The range will be picked up from the SeqFeature boundaries:</p>

<pre> $segment = Bio::DB::SeqFeature::Segment-&gt;new($feature);        # for Bio::DB::SeqFeature
 $segment = Bio::DB::SeqFeature::Segment-&gt;new($feature,$store); # for other Bio::SeqFeatureI objects
</pre>
<p>The segment object implements the full Bio::SeqFeature::CollectionI interface, thereby allowing you to iterate over all features in the range.</p> <h2>PUBLIC METHODS</h2>
<p>The following are public methods intended for external use.</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $segment = Bio::DB::SeqFeature::Segment-&gt;new(@options)
 Function: create a new Segment object
 Returns : A Bio::DB::SeqFeature::Segment object
 Args    : several - see below
 Status  : public
</pre>
<p>This class method creates a Bio::DB::SeqFeature::Segment object. You must provide a Bio::DB::SeqFeature::Store as well as the coordinates of the segment. These arguments can be provided explicitly or indirectly.</p>
<p>First form:</p>

<pre> $segment = Bio::DB::SeqFeature::Segment-&gt;new($store,$seqid,$start,$end,$strand)
</pre>
<p>In this form a segment is defined by a Bio::DB::SeqFeature::Store, the sequence ID, the start, end and strand. This is the form that is invoked internally by Bio::DB::SeqFeature::Store when you call its <b>segment()</b> method.</p>
<p>Second form:</p>

<pre> $segment = Bio::DB::SeqFeature::Segment-&gt;new($seqfeature [,$store]);
</pre>
<p>In this form, you pass <b>new()</b> a Bio::SeqFeatureI object. The segment is constructed from the seq_id and coordinates are taken from the object. If you pass a store-aware seqfeature object (e.g. Bio::DB::SeqFeature) then the store database is also derived from the feature. Otherwise you will have to pass the store as a second argument.</p> <h3>features</h3>
<pre> Title   : features
 Usage   : @features = $segment-&gt;features(@args)
 Function: fetch seqfeatures that overlap the segment
 Returns : list of features
 Args    : see below
 Status  : Public
</pre>
<p>This is the workhorse for feature query and retrieval. It takes a series of -name=&gt;$value arguments filter arguments. Features that match all the filters are returned.</p>

<pre>  Argument       Value
  --------       -----
 Location filters:
  -strand        Strand
  -range_type    Type of range match ('overlaps','contains','contained_in')
 Name filters:
  -name          Name of feature (may be a glob expression)
  -aliases       If true, match aliases as well as display names
  -class         Archaic argument for backward compatibility.
                  (-class=&gt;'Clone',-name=&gt;'ABC123') is equivalent
                  to (-name=&gt;'Clone:ABC123')
 Type filters:
  -types         List of feature types (array reference) or one type (scalar)
  -type          Synonym for the above
  -primary_tag   Synonym for the above
  -attributes    Hashref of attribute=&gt;value pairs as per
                    get_features_by_attribute(). Multiple alternative values
                    can be matched by providing an array reference.
  -attribute     synonym for -attributes
</pre>
<p>This is identical to the Bio::DB::SeqFeature::Store-&gt;<b>features()</b> method, except that the -seq_id, -start, and -end arguments are provided by the segment object. If a simple list of arguments is provided, then the list is taken to be the set of feature types (primary tags) to filter on.</p>
<p>Examples:</p>
<p>All features that overlap the current segment:</p>

<pre> @features = $segment-&gt;features;
</pre>
<p>All features of type mRNA that overlap the current segment:</p>

<pre> @features = $segment-&gt;features('mRNA');
</pre>
<p>All features that are completely contained within the current segment:</p>

<pre> @features = $segment-&gt;features(-range_type=&gt;'contains');
</pre>
<p>All &quot;confirmed&quot; mRNAs that overlap the current segment:</p>

<pre> @features = $segment-&gt;features(-attributes=&gt;{confirmed=&gt;1},-type=&gt;'mRNA');
</pre> <h3>get_seq_stream</h3>
<pre> Title   : get_seq_stream
 Usage   : $iterator = $segment-&gt;get_seq_stream(@args)
 Function: return an iterator across all features in the database
 Returns : a Bio::DB::SeqFeature::Store::Iterator object
 Args    : (optional) the feature() method
 Status  : public
</pre>
<p>This is identical to Bio::DB::SeqFeature::Store-&gt;<b>get_seq_stream()</b> except that the location filter is always automatically applied so that the iterator you receive returns features that overlap the segment's region.</p>
<p>When called without any arguments this method will return an iterator object that will traverse all indexed features in the database that overlap the segment's region. Call the iterator's <b>next_seq()</b> method to step through them (in no particular order):</p>

<pre>  my $iterator = $db-&gt;get_seq_stream;
  while (my $feature = $iterator-&gt;next_seq) {
    print $feature-&gt;primary_tag,' ',$feature-&gt;display_name,&quot;\n&quot;;
  }
</pre>
<p>You can select a subset of features by passing a series of filter arguments. The arguments are identical to those accepted by $segment-&gt;<b>features()</b>.</p>
<p><b>get_feature_stream()</b> ican be used as a synonym for this method.</p> <h3>store</h3>
<pre> Title   : store
 Usage   : $store = $segment-&gt;store
 Function: return the Bio::DB::SeqFeature::Store object associated with the segment
 Returns : a Bio::DB::SeqFeature::Store: object
 Args    : none
 Status  : public
</pre> <h3>primary_tag, type,</h3>
<pre> Title   : primary_tag,type
 Usage   : $primary_tag = $segment-&gt;primary_tag
 Function: returns the string &quot;region&quot;
 Returns : &quot;region&quot;
 Args    : none
 Status  : public
</pre>
<p>The primary_tag method returns the constant tag &quot;region&quot;. <b>type()</b> is a synonym for this method.</p> <h3>as_string</h3>
<pre> Title   : as_string
 Usage   : $name = $segment-&gt;as_string
 Function: expands the object into a human-readable string
 Returns : &quot;seq_id:start..end&quot;
 Args    : none
 Status  : public
</pre>
<p>The <b>as_string()</b> method is overloaded into the &quot;&quot; operator so that the object is represented as a human readable string in the form &quot;seq_id:start..end&quot; when used in a string context.</p> <h3>rel2abs</h3>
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
<p>This function takes a list of positions in absolute coordinates and returns a list expressed in relative coordinates.</p> <h3>Bio::SeqFeatureI compatibility methods</h3>
<p>For convenience, segments are interchangeable with Bio::SeqFeature objects in many cases. This means that segments can be passed to BioPerl modules that expect Bio::SeqFeature objects and they should work as expected. The primary tag of segment objects is &quot;region&quot; (SO:0000001 &quot;Continous sequence &gt;=1 base pair&quot;).</p>
<p>All these methods are read-only except for the primary_id, which can be get or set.</p>
<p>The following Bio::SeqFeatureI methods are supported:</p>
<dl> 
<dt>start</dt> 
 
<dt>end</dt> 
 
<dt>seq_id</dt> 
 
<dt>strand</dt> 
 
<dt>length</dt> 
 
<dt>display_name</dt> 
 
<dt>primary_id</dt> 
 
<dt>primary_tag (always returns &quot;region&quot;)</dt> 
 
<dt>source_tag (always returns &quot;Bio::DB::SeqFeature::Segment&quot;)</dt> 
 
<dt>get_SeqFeatures (always returns an empty list)</dt> 
 
<dt>seq</dt> 
 
<dt>entire_seq</dt> 
 
<dt>location</dt> 
 
<dt>All Bio::RangeI methods</dt> 

</dl> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::bdb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
