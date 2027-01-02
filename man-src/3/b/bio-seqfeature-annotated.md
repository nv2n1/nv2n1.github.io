---
title: "Bio::SeqFeature::Annotated(3)"
name: "bio-seqfeature-annotated"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-annotated/"
description: "Bio::SeqFeature::Annotated – PLEASE PUT SOMETHING HERE"
---

<p>Bio::SeqFeature::Annotated – PLEASE PUT SOMETHING HERE</p> <h2>SYNOPSIS</h2>
<pre><code>    # none yet, complain to authors</code></pre><h2>DESCRIPTION</h2>
<p>None yet, complain to authors.</p> <h2>Implemented Interfaces</h2>
<p>This class implements the following interfaces.</p>
<dl> 
<dt>Bio::SeqFeatureI</dt> 
<dd>Note that this includes implementing Bio::RangeI.</dd> 
<dt>Bio::AnnotatableI</dt> 
 
<dt>Bio::FeatureHolderI</dt> 
<dd>Features held by a feature are essentially sub-features.</dd>
</dl> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://bugzilla.open-bio.org/
</pre> <h2>AUTHOR - Allen Day</h2>
<p>Allen Day &lt;allenday at ucla.edu&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>PREAMBLE</h2>
<p>Okay, where to start...</p>
<p>The original idea for this class appears to lump all SeqFeatureI data (primary_tag, source_tag, etc) into AnnotationI objects into an Bio::Annotation::Collection. The type is then checked against SOFA.</p>
<p>There have been several requests to have type checking be optionally run.</p>
<p>Bio::FeatureHolderI::create_hierarchy_from_ParentIDs Bio::FeatureHolderI::feature_count Bio::FeatureHolderI::get_all_SeqFeatures Bio::FeatureHolderI::set_ParentIDs_from_hierarchy Bio::RangeI::contains Bio::RangeI::disconnected_ranges Bio::RangeI::equals Bio::RangeI::intersection Bio::RangeI::offsetStranded Bio::RangeI::overlap_extent Bio::RangeI::overlaps Bio::RangeI::subtract Bio::RangeI::union Bio::SeqFeature::Annotated::Dumper Bio::SeqFeature::Annotated::MAX_TYPE_CACHE_MEMBERS Bio::SeqFeature::Annotated::add_Annotation Bio::SeqFeature::Annotated::add_SeqFeature Bio::SeqFeature::Annotated::add_tag_value Bio::SeqFeature::Annotated::add_target Bio::SeqFeature::Annotated::annotation Bio::SeqFeature::Annotated::attach_seq Bio::SeqFeature::Annotated::display_name Bio::SeqFeature::Annotated::each_target Bio::SeqFeature::Annotated::end Bio::SeqFeature::Annotated::entire_seq Bio::SeqFeature::Annotated::frame Bio::SeqFeature::Annotated::from_feature Bio::SeqFeature::Annotated::get_Annotations Bio::SeqFeature::Annotated::get_SeqFeatures Bio::SeqFeature::Annotated::get_all_tags Bio::SeqFeature::Annotated::get_tag_values Bio::SeqFeature::Annotated::get_tagset_values Bio::SeqFeature::Annotated::has_tag Bio::SeqFeature::Annotated::length Bio::SeqFeature::Annotated::location Bio::SeqFeature::Annotated::name Bio::SeqFeature::Annotated::new Bio::SeqFeature::Annotated::phase Bio::SeqFeature::Annotated::primary_tag Bio::SeqFeature::Annotated::remove_Annotations Bio::SeqFeature::Annotated::remove_SeqFeatures Bio::SeqFeature::Annotated::remove_tag Bio::SeqFeature::Annotated::score Bio::SeqFeature::Annotated::seq Bio::SeqFeature::Annotated::seq_id Bio::SeqFeature::Annotated::source Bio::SeqFeature::Annotated::source_tag Bio::SeqFeature::Annotated::start Bio::SeqFeature::Annotated::strand Bio::SeqFeature::Annotated::type Bio::SeqFeature::Annotated::uri_escape Bio::SeqFeature::Annotated::uri_unescape Bio::SeqFeature::TypedSeqFeatureI::croak Bio::SeqFeature::TypedSeqFeatureI::ontology_term Bio::SeqFeatureI::generate_unique_persistent_id Bio::SeqFeatureI::gff_string Bio::SeqFeatureI::primary_id Bio::SeqFeatureI::spliced_seq</p> <h2>ATTRIBUTE ACCESSORS FOR Bio::SeqFeature::Annotated</h2> <h3>from_feature</h3>
<pre>  Usage: $obj-&gt;from_feature($myfeature);
  Desc : initialize this object with the contents of another feature
         object.  Useful for converting objects like
         L&lt;Bio::SeqFeature::Generic&gt; to this class
  Ret  : nothing meaningful
  Args : a single object of some other feature type,
  Side Effects: throws error on failure
  Example:
</pre> <h3><b>seq_id()</b></h3>
<pre> Usage   : $obj-&gt;seq_id($newval)
 Function: holds a string corresponding to the unique
           seq_id of the sequence underlying the feature
           (e.g. database accession or primary key).
 Returns : string representing the seq_id.
 Args    : on set, some string or a Bio::Annotation::SimpleValue object.
</pre> <h3><b>name()</b></h3>
<pre> Usage   : $obj-&gt;name($newval)
 Function: human-readable name for the feature.
 Returns : value of name (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>type()</b></h3>
<pre> Usage   : $obj-&gt;type($newval)
 Function: a SOFA type for the feature.
 Returns : Bio::Annotation::OntologyTerm object representing the type.
           NB: to get a string, use primary_tag().
 Args    : on set, Bio::Annotation::OntologyTerm object.
           NB: to set a string (SOFA name or identifier), use primary_tag()
</pre> <h3><b>source()</b></h3>
<pre> Usage   : $obj-&gt;source($newval)
 Function: holds the source of the feature.
 Returns : a Bio::Annotation::SimpleValue representing the source.
           NB: to get a string, use source_tag()
 Args    : on set, a Bio::Annotation::SimpleValue object.
           NB: to set a string, use source_tag()
</pre> <h3><b>score()</b></h3>
<pre> Usage   : $score = $feat-&gt;score()
           $feat-&gt;score($score)
 Function: holds a value corresponding to the score of the feature.
 Returns : a string representing the score.
 Args    : on set, a scalar or a Bio::Annotation::SimpleValue object.
</pre> <h3><b>phase()</b></h3>
<pre> Usage   : $phase = $feat-&gt;phase()
           $feat-&gt;phase($phase)
 Function: get/set on phase information
 Returns : a string 0,1,2,'.'
 Args    : on set, one of 0,1,2,'.' or a Bio::Annotation::SimpleValue
           object holding one of 0,1,2,'.' as its value.
</pre> <h3><b>frame()</b></h3>
<pre> Usage   : $frame = $feat-&gt;frame()
           $feat-&gt;frame($phase)
 Function: get/set on phase information
 Returns : a string 0,1,2,'.'
 Args    : on set, one of 0,1,2,'.' or a Bio::Annotation::SimpleValue
           object holding one of 0,1,2,'.' as its value.
</pre> <h2>SHORTCUT METHODS TO ACCESS Bio::AnnotatableI INTERFACE METHODS</h2> <h3><b>add_Annotation()</b></h3>
<pre> Usage   :
 Function: $obj-&gt;add_Annotation() is a shortcut to $obj-&gt;annotation-&gt;add_Annotation
 Returns : 
 Args    :
</pre> <h3><b>remove_Annotations()</b></h3>
<pre> Usage   :
 Function: $obj-&gt;remove_Annotations() is a shortcut to $obj-&gt;annotation-&gt;remove_Annotations
 Returns : 
 Args    :
</pre> <h2>INTERFACE METHODS FOR Bio::SeqFeatureI</h2>
<p>Note that no methods are deprecated. Any SeqFeatureI methods must return strings (no objects).</p> <h3><b>display_name()</b></h3> <h3><b>primary_tag()</b></h3> <h3><b>source_tag()</b></h3> <h3><b>attach_seq()</b></h3>
<pre> Usage   : $sf-&gt;attach_seq($seq)
 Function: Attaches a Bio::Seq object to this feature. This
           Bio::Seq object is for the *entire* sequence: ie
           from 1 to 10000
 Returns : TRUE on success
 Args    : a Bio::PrimarySeqI compliant object
</pre> <h3><b>seq()</b></h3>
<pre> Usage   : $tseq = $sf-&gt;seq()
 Function: returns a truncated version of seq() with bounds matching this feature
 Returns : sub seq (a Bio::PrimarySeqI compliant object) on attached sequence
           bounded by start &amp; end, or undef if there is no sequence attached
 Args    : none
</pre> <h3><b>entire_seq()</b></h3>
<pre> Usage   : $whole_seq = $sf-&gt;entire_seq()
 Function: gives the entire sequence that this seqfeature is attached to
 Returns : a Bio::PrimarySeqI compliant object, or undef if there is no
           sequence attached
 Args    : none
</pre> <h2>INTERFACE METHODS FOR Bio::RangeI</h2>
<pre> as inherited via Bio::SeqFeatureI
</pre> <h3><b>length()</b></h3>
<pre> Usage   : $feature-&gt;length()
 Function: Get the feature length computed as $feat-&gt;end - $feat-&gt;start + 1
 Returns : integer
 Args    : none
</pre> <h3><b>start()</b></h3>
<pre> Usage   : $obj-&gt;start($newval)
 Function: Get/set on the start coordinate of the feature
 Returns : integer
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>end()</b></h3>
<pre> Usage   : $obj-&gt;end($newval)
 Function: Get/set on the end coordinate of the feature
 Returns : integer
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3><b>strand()</b></h3>
<pre> Usage   : $strand = $feat-&gt;strand($newval)
 Function: get/set on strand information, being 1,-1 or 0
 Returns : -1,1 or 0
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h2>INTERFACE METHODS FOR Bio::FeatureHolderI</h2>
<p>This includes methods for retrieving, adding, and removing features. Since this is already a feature, features held by this feature holder are essentially sub-features.</p> <h3>get_SeqFeatures</h3>
<pre> Usage   : @feats = $feat-&gt;get_SeqFeatures();
 Function: Returns an array of Bio::SeqFeatureI objects
 Returns : An array
 Args    : none
</pre> <h3><b>add_SeqFeature()</b></h3>
<pre> Usage   : $feat-&gt;add_SeqFeature($subfeat);
           $feat-&gt;add_SeqFeature($subfeat,'EXPAND')
 Function: adds a SeqFeature into the subSeqFeature array.
           with no 'EXPAND' qualifer, subfeat will be tested
           as to whether it lies inside the parent, and throw
           an exception if not.
           If EXPAND is used, the parent''s start/end/strand will
           be adjusted so that it grows to accommodate the new
           subFeature
 Example :
 Returns : nothing
 Args    : a Bio::SeqFeatureI object
</pre> <h3><b>remove_SeqFeatures()</b></h3>
<pre> Usage   : $obj-&gt;remove_SeqFeatures
 Function: Removes all sub SeqFeatures.  If you want to remove only a subset,
           remove that subset from the returned array, and add back the rest.
 Returns : The array of Bio::SeqFeatureI implementing sub-features that was
           deleted from this feature.
 Args    : none
</pre> <h2>INTERFACE METHODS FOR Bio::AnnotatableI</h2> <h3><b>annotation()</b></h3>
<pre> Usage   : $obj-&gt;annotation($annot_obj)
 Function: Get/set the annotation collection object for annotating this
           feature.
 Returns : A Bio::AnnotationCollectionI object
 Args    : newvalue (optional)
</pre> <h3><b>location()</b></h3>
<pre> Usage   : my $location = $seqfeature-&gt;location()
 Function: returns a location object suitable for identifying location 
           of feature on sequence or parent feature  
 Returns : Bio::LocationI object
 Args    : [optional] Bio::LocationI object to set the value to.
</pre> <h3><b>add_target()</b></h3>
<pre> Usage   : $seqfeature-&gt;add_target(Bio::LocatableSeq-&gt;new(...));
 Function: adds a target location on another reference sequence for this feature
 Returns : true on success
 Args    : a Bio::LocatableSeq object
</pre> <h3><b>each_target()</b></h3>
<pre> Usage   : @targets = $seqfeature-&gt;each_target();
 Function: Returns a list of Bio::LocatableSeqs which are the locations of this object.
           To obtain the &quot;primary&quot; location, see L&lt;/location()&gt;.
 Returns : a list of 0..N Bio::LocatableSeq objects
 Args    : none
</pre> <h3>_expand_region</h3>
<pre> Title   : _expand_region
 Usage   : $self-&gt;_expand_region($feature);
 Function: Expand the total region covered by this feature to
           accomodate for the given feature.
           May be called whenever any kind of subfeature is added to this
           feature. add_SeqFeature() already does this.
 Returns : 
 Args    : A Bio::SeqFeatureI implementing object.
</pre> <h3>get_Annotations</h3>
<pre> Usage   : my $parent   = $obj-&gt;get_Annotations('Parent');
           my @parents = $obj-&gt;get_Annotations('Parent');
 Function: a wrapper around Bio::Annotation::Collection::get_Annotations().
 Returns : returns annotations as
           Bio::Annotation::Collection::get_Annotations() does, but
           additionally returns a single scalar in scalar context
           instead of list context so that if an annotation tag
           contains only a single value, you can do:
           $parent = $feature-&gt;get_Annotations('Parent');
           instead of:
           ($parent) = ($feature-&gt;get_Annotations('Parent'))[0];
           if the 'Parent' tag has multiple values and is called in a
           scalar context, the number of annotations is returned.
 Args    : an annotation tag name.
</pre> <h2>Bio::SeqFeatureI implemented methods</h2>
<p>These are specialized implementations of SeqFeatureI methods which call the internal Bio::Annotation::AnnotationCollection object. Just prior to the 1.5 release the below methods were moved from Bio::SeqFeatureI to Bio::AnnotatableI, and having Bio::SeqFeatureI inherit Bio::AnnotatableI. This behavior forced all Bio::SeqFeatureI-implementing classes to use Bio::AnnotationI objects for any data. It is the consensus of the core developers that this be rolled back in favor of a more flexible approach by rolling back the above changes and making this class Bio::AnnotatableI. The SeqFeatureI tag-related methods are reimplemented in order to approximate the same behavior as before.</p>
<p>The methods below allow mapping of the &quot;<b>get_tag_values()</b>&quot;-style annotation access to Bio::AnnotationCollectionI. These need not be implemented in a Bio::AnnotationCollectionI compliant class, as they are built on top of the methods. For usage, see Bio::SeqFeatureI.</p> <h3>has_tag</h3> <h3>add_tag_value</h3> <h3>get_tag_values</h3>
<pre> Usage   : @annotations = $obj-&gt;get_tag_values($tag)
 Function: returns annotations corresponding to $tag
 Returns : a list of scalars
 Args    : tag name
</pre> <h3>get_tagset_values</h3>
<pre> Usage   : @annotations = $obj-&gt;get_tagset_values($tag1,$tag2)
 Function: returns annotations corresponding to a list of tags.
           this is a convenience method equivalent to multiple calls
           to get_tag_values with each tag in the list.
 Returns : a list of Bio::AnnotationI objects.
 Args    : a list of tag names
</pre> <h3>get_all_tags</h3>
<pre> Usage   : @tags = $obj-&gt;get_all_tags()
 Function: returns a list of annotation tag names.
 Returns : a list of tag names
 Args    : none
</pre> <h3>remove_tag</h3>
<pre> Usage   : See remove_Annotations().
 Function:
 Returns : 
 Args    : 
 Note    : Contrary to what the name suggests, this method removes
           all annotations corresponding to $tag, not just a
           single anntoation.
</pre>
