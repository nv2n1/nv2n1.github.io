---
title: "Bio::DB::SeqFeature::NormalizedFeature(3)"
name: "bio-db-seqfeature-normalizedfeature"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-db-seqfeature-normalizedfeature/"
description: "Bio::DB::SeqFeature::NormalizedFeature – Normalized feature for use with Bio::DB::SeqFeature::Store"
---

<p>Bio::DB::SeqFeature::NormalizedFeature -- Normalized feature for use with Bio::DB::SeqFeature::Store</p> <h2>SYNOPSIS</h2>
<pre><code> use Bio::DB::SeqFeature::Store;
 # Open the sequence database
 my $db      = Bio::DB::SeqFeature::Store-&gt;new( -adaptor =&gt; 'DBI::mysql',
                                                -dsn     =&gt; 'dbi:mysql:test');
 my ($feature)   = $db-&gt;get_features_by_name('ZK909');
 my @subfeatures = $feature-&gt;get_SeqFeatures();
 my @exons_only  = $feature-&gt;get_SeqFeatures('exon');
 # create a new object
 $db-&gt;seqfeature_class('Bio::DB::SeqFeature::NormalizedFeature');
 my $new = $db-&gt;new_feature(-primary_tag=&gt;'gene',
                            -seq_id     =&gt; 'chr3',
                            -start      =&gt; 10000,
                            -end        =&gt; 11000);
 # add a new exon
 $feature-&gt;add_SeqFeature($db-&gt;new_feature(-primary_tag=&gt;'exon',
                                           -seq_id     =&gt; 'chr3',
                                           -start      =&gt; 5000,
                                           -end        =&gt; 5551));</code></pre><h2>DESCRIPTION</h2>
<p>The Bio::DB::SeqFeature::NormalizedFeature object is an alternative representation of SeqFeatures for use with Bio::DB::SeqFeature::Store database system. It is identical to Bio::DB::SeqFeature, except that instead of storing feature/subfeature relationships in a database table, the information is stored in the object itself. This actually makes the objects somewhat inconvenient to work with from SQL, but does speed up access somewhat.</p>
<p>To use this class, pass the name of the class to the Bio::DB::SeqFeature::Store object's <b>seqfeature_class()</b> method. After this, $db-&gt;<b>new_feature()</b> will create objects of type Bio::DB::SeqFeature::NormalizedFeature. If you are using the GFF3 loader, pass Bio::DB::SeqFeature::Store::GFF3Loader-&gt;<b>new()</b> the -seqfeature_class argument:</p>

<pre>  use Bio::DB::SeqFeature::Store::GFF3Loader;
  my $store  = connect_to_db_somehow();
  my $loader = Bio::DB::SeqFeature::Store::GFF3Loader-&gt;new(
                -store=&gt;$db,
                -seqfeature_class =&gt; 'Bio::DB::SeqFeature::NormalizedFeature'
               );
</pre> <h3>new</h3>
<pre> Title   : new
 Usage   : $feature = Bio::DB::SeqFeature::NormalizedFeature-&gt;new(@args)
 Function: create a new feature
 Returns : the new seqfeature
 Args    : see below
 Status  : public
</pre>
<p>This method creates and, if possible stores into a database, a new Bio::DB::SeqFeature::NormalizedFeature object using the specialized Bio::DB::SeqFeature class.</p>
<p>The arguments are the same to Bio::SeqFeature::Generic-&gt;<b>new()</b> and Bio::Graphics::Feature-&gt;<b>new()</b>. The most important difference is the <b>-store</b> option, which if present creates the object in a Bio::DB::SeqFeature::Store database, and he <b>-index</b> option, which controls whether the feature will be indexed for retrieval (default is true). Ordinarily, you would only want to turn indexing on when creating top level features, and off only when storing subfeatures. The default is on.</p>
<p>Arguments are as follows:</p>

<pre>  -seq_id       the reference sequence
  -start        the start position of the feature
  -end          the stop position of the feature
  -display_name the feature name (returned by seqname)
  -primary_tag  the feature type (returned by primary_tag)
  -source       the source tag
  -score        the feature score (for GFF compatibility)
  -desc         a description of the feature
  -segments     a list of subfeatures (see Bio::Graphics::Feature)
  -subtype      the type to use when creating subfeatures
  -strand       the strand of the feature (one of -1, 0 or +1)
  -phase        the phase of the feature (0..2)
  -url          a URL to link to when rendered with Bio::Graphics
  -attributes   a hashref of tag value attributes, in which the key is the tag
                  and the value is an array reference of values
  -store        a previously-opened Bio::DB::SeqFeature::Store object
  -index        index this feature if true
</pre>
<p>Aliases:</p>

<pre>  -id           an alias for -display_name
  -seqname      an alias for -display_name
  -display_id   an alias for -display_name
  -name         an alias for -display_name
  -stop         an alias for end
  -type         an alias for primary_tag
</pre> <h3>Bio::SeqFeatureI methods</h3>
<p>The following Bio::SeqFeatureI methods are supported:</p>

<pre> seq_id(), start(), end(), strand(), get_SeqFeatures(),
 display_name(), primary_tag(), source_tag(), seq(),
 location(), primary_id(), overlaps(), contains(), equals(),
 intersection(), union(), has_tag(), remove_tag(),
 add_tag_value(), get_tag_values(), get_all_tags()
</pre>
<p>Some methods that do not make sense in the context of a genome annotation database system, such as <b>attach_seq()</b>, are not supported.</p>
<p>Please see Bio::SeqFeatureI for more details.</p> <h3>add_SeqFeature</h3>
<pre> Title   : add_SeqFeature
 Usage   : $flag = $feature-&gt;add_SeqFeature(@features)
 Function: Add subfeatures to the feature
 Returns : true if successful
 Args    : list of Bio::SeqFeatureI objects
 Status  : public
</pre>
<p>Add one or more subfeatures to the feature. For best results, subfeatures should be of the same class as the parent feature (i.e. don't try mixing Bio::DB::SeqFeature::NormalizedFeature with other feature types).</p>
<p>An alias for this method is <b>add_segment()</b>.</p> <h3>update</h3>
<pre> Title   : update
 Usage   : $flag = $feature-&gt;update()
 Function: Update feature in the database
 Returns : true if successful
 Args    : none
 Status  : public
</pre>
<p>After changing any fields in the feature, call <b>update()</b> to write it to the database. This is not needed for <b>add_SeqFeature()</b> as <b>update()</b> is invoked automatically.</p> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeature
 Usage   : @subfeatures = $feature-&gt;get_SeqFeatures([@types])
 Function: return subfeatures of this feature
 Returns : list of subfeatures
 Args    : list of subfeature primary_tags (optional)
 Status  : public
</pre>
<p>This method extends the Bio::SeqFeatureI <b>get_SeqFeatures()</b> slightly by allowing you to pass a list of primary_tags, in which case only subfeatures whose primary_tag is contained on the list will be returned. Without any types passed all subfeatures are returned.</p> <h3>object_store</h3>
<pre> Title   : object_store
 Usage   : $store = $feature-&gt;object_store([$new_store])
 Function: get or set the database handle
 Returns : current database handle
 Args    : new database handle (optional)
 Status  : public
</pre>
<p>This method will get or set the Bio::DB::SeqFeature::Store object that is associated with the feature. After changing the store, you should probably unset the feature's <b>primary_id()</b> and call <b>update()</b> to ensure that the object is written into the database as a new feature.</p> <h3>overloaded_names</h3>
<pre> Title   : overloaded_names
 Usage   : $overload = $feature-&gt;overloaded_names([$new_overload])
 Function: get or set overloading of object strings
 Returns : current flag
 Args    : new flag (optional)
 Status  : public
</pre>
<p>For convenience, when objects of this class are stringified, they are represented in the form &quot;primary_tag(display_name)&quot;. To turn this feature off, call <b>overloaded_names()</b> with a false value. You can invoke this on an individual feature object or on the class:</p>

<pre>  Bio::DB::SeqFeature::NormalizedFeature-&gt;overloaded_names(0);
</pre> <h3>segment</h3>
<pre> Title   : segment
 Usage   : $segment = $feature-&gt;segment
 Function: return a Segment object corresponding to feature
 Returns : a Bio::DB::SeqFeature::Segment
 Args    : none
 Status  : public
</pre>
<p>This turns the feature into a Bio::DB::SeqFeature::Segment object, which you can then use to query for overlapping features. See Bio::DB::SeqFeature::Segment.</p> <h3>AUTOLOADED methods</h3>
<pre> @subfeatures = $feature-&gt;Exon;
</pre>
<p>If you use an unknown method that begins with a capital letter, then the feature autogenerates a call to <b>get_SeqFeatures()</b> using the lower-cased method name as the primary_tag. In other words $feature-&gt;Exon is equivalent to:</p>

<pre> @subfeature s= $feature-&gt;get_SeqFeatures('exon')
</pre>
<p>If you use an unknown method that begins with Tag_(tagname), Att_(tagname) Is_(tagname), then it will be the same as calling the <b>each_tag_value()</b> method with the tagname. In a list context, these autogenerated procedures return the list of results. In scalar context, they return the first item in the list!!</p> <h3>load_id</h3>
<pre> Title   : load_id
 Usage   : $id = $feature-&gt;load_id
 Function: get the GFF3 load ID
 Returns : the GFF3 load ID (string)
 Args    : none
 Status  : public
</pre>
<p>For features that were originally loaded by the GFF3 loader, this method returns the GFF3 load ID. This method may not be supported in future versions of the module.</p> <h3>notes</h3>
<pre> Title   : notes
 Usage   : @notes = $feature-&gt;notes
 Function: get contents of the GFF3 Note tag
 Returns : List of GFF3 Note tags
 Args    : none
 Status  : public
</pre>
<p>For features that were originally loaded by the GFF3 loader, this method returns the contents of the Note tag as a list. This is a convenience for Bio::Graphics, which looks for <b>notes()</b> when it constructs a default description line.</p> <h3>primary_id</h3>
<pre> Title   : primary_id
 Usage   : $id = $feature-&gt;primary_id([$new_id])
 Function: get/set the feature's database ID
 Returns : the current primary ID
 Args    : none
 Status  : public
</pre>
<p>This method gets or sets the primary ID of the feature in the underlying Bio::DB::SeqFeature::Store database. If you change this field and then call <b>update()</b>, it will have the effect of making a copy of the feature in the database under a new ID.</p> <h3>target</h3>
<pre> Title   : target
 Usage   : $segment = $feature-&gt;target
 Function: return the segment correspondent to the &quot;Target&quot; attribute
 Returns : a Bio::DB::SeqFeature::Segment object
 Args    : none
 Status  : public
</pre>
<p>For features that are aligned with others via the GFF3 Target attribute, this returns a segment corresponding to the aligned region. The CIGAR gap string is not yet supported.</p> <h3>Internal methods</h3>
<dl> 
<dt>$feature-&gt;<b>as_string()</b></dt> 
<dd>Internal method used to implement overloaded stringification.</dd> 
<dt>$boolean = $feature-&gt;type_match(@list_of_types)</dt> 
<dd>Internal method that will return true if the feature's primary_tag and source_tag match any of the list of types (in primary_tag:source_tag format) provided.</dd>
</dl> <h2>BUGS</h2>
<p>This is an early version, so there are certainly some bugs. Please use the BioPerl bug tracking system to report bugs.</p> <h2>SEE ALSO</h2>
<p>bioperl, Bio::DB::SeqFeature, Bio::DB::SeqFeature::Store, Bio::DB::SeqFeature::Segment, Bio::DB::SeqFeature::GFF3Loader, Bio::DB::SeqFeature::Store::DBI::mysql, Bio::DB::SeqFeature::Store::bdb</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;.</p>
<p>Copyright (c) 2006 Cold Spring Harbor Laboratory.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
