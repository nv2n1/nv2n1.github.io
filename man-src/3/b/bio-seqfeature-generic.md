---
title: "Bio::SeqFeature::Generic(3)"
name: "bio-seqfeature-generic"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-seqfeature-generic/"
description: "Bio::SeqFeature::Generic – Generic SeqFeature"
---

<p>Bio::SeqFeature::Generic – Generic SeqFeature</p> <h2>SYNOPSIS</h2>
<pre><code>   $feat = Bio::SeqFeature::Generic-&gt;new( 
            -start        =&gt; 10, 
            -end          =&gt; 100,
            -strand       =&gt; -1, 
            -primary      =&gt; 'repeat', # -primary_tag is a synonym
            -source_tag   =&gt; 'repeatmasker',
            -display_name =&gt; 'alu family',
            -score        =&gt; 1000,
            -tag          =&gt; { new =&gt; 1,
                               author =&gt; 'someone',
                               sillytag =&gt; 'this is silly!' } );
   $feat = Bio::SeqFeature::Generic-&gt;new( -gff_string =&gt; $string );
   # if you want explicitly GFF1
   $feat = Bio::SeqFeature::Generic-&gt;new( -gff1_string =&gt; $string );
   # add it to an annotated sequence
   $annseq-&gt;add_SeqFeature($feat);</code></pre><h2>DESCRIPTION</h2>
<p>Bio::SeqFeature::Generic is a generic implementation for the Bio::SeqFeatureI interface, providing a simple object to provide all the information for a feature on a sequence.</p>
<p>For many Features, this is all you will need to use (for example, this is fine for Repeats in DNA sequence or Domains in protein sequence). For other features, which have more structure, this is a good base class to extend using inheritance to have new things: this is what is done in the Bio::SeqFeature::Gene, Bio::SeqFeature::Transcript and Bio::SeqFeature::Exon, which provide well coordinated classes to represent genes on DNA sequence (for example, you can get the protein sequence out from a transcript class).</p>
<p>For many Features, you want to add some piece of information, for example a common one is that this feature is 'new' whereas other features are 'old'. The tag system, which here is implemented using a hash can be used here. You can use the tag system to extend the Bio::SeqFeature::Generic programmatically: that is, you know that you have read in more information into the tag 'mytag' which you can then retrieve. This means you do not need to know how to write inherited Perl to provide more complex information on a feature, and/or, if you do know but you do not want to write a new class every time you need some extra piece of information, you can use the tag system to easily store and then retrieve information.</p>
<p>The tag system can be written in/out of GFF format, and also into EMBL format via the Bio::SeqIO system</p> <h2>Implemented Interfaces</h2>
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

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Ewan Birney &lt;birney@sanger.ac.uk&gt;</p> <h2>DEVELOPERS</h2>
<p>This class has been written with an eye out for inheritance. The fields the actual object hash are:</p>

<pre>   _gsf_tag_hash  = reference to a hash for the tags
   _gsf_sub_array = reference to an array for subfeatures
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>set_attributes</h3>
<pre> Title   : set_attributes
 Usage   :
 Function: Sets a whole array of parameters at once.
 Example :
 Returns : none
 Args    : Named parameters, in the form as they would otherwise be passed
           to new(). Currently recognized are:
                    -start          start position
                    -end            end position
                    -strand         strand
                    -phase          the phase of the feature (0..2)
                    -primary_tag    primary tag 
                    -primary        (synonym for -primary_tag)
                    -source_tag     source tag
                    -source         (synonym for -source_tag)
                    -frame          frame
                    -score          score value
                    -tag            a reference to a tag/value hash
                    -gff_string     GFF v.2 string to initialize from
                    -gff1_string    GFF v.1 string to initialize from
                    -seq_id         the display name of the sequence
                    -annotation     the AnnotationCollectionI object
                    -location       the LocationI object
</pre> <h3>direct_new</h3>
<pre> Title   : direct_new
 Usage   : my $feat = Bio::SeqFeature::Generic-&gt;direct_new;
 Function: create a blessed hash - for performance improvement in 
           object creation
 Returns : Bio::SeqFeature::Generic object
 Args    : none
</pre> <h3>location</h3>
<pre> Title   : location
 Usage   : my $location = $feat-&gt;location();
 Function: returns a location object suitable for identifying location 
           of feature on sequence or parent feature  
 Returns : Bio::LocationI object
 Args    : [optional] Bio::LocationI object to set the value to.
</pre> <h3>start</h3>
<pre> Title   : start
 Usage   : my $start = $feat-&gt;start;
           $feat-&gt;start(20);
 Function: Get/set on the start coordinate of the feature
 Returns : integer
 Args    : none
</pre> <h3>end</h3>
<pre> Title   : end
 Usage   : my $end = $feat-&gt;end;
           $feat-&gt;end($end);
 Function: get/set on the end coordinate of the feature
 Returns : integer
 Args    : none
</pre> <h3>length</h3>
<pre> Title   : length
 Usage   : my $len = $feat-&gt;length;
 Function: Get the feature length computed as:
              $feat-&gt;end - $feat-&gt;start + 1
 Returns : integer
 Args    : none
</pre> <h3>strand</h3>
<pre> Title   : strand
 Usage   : my $strand = $feat-&gt;strand();
           $feat-&gt;strand($strand);
 Function: get/set on strand information, being 1,-1 or 0
 Returns : -1,1 or 0
 Args    : none
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : my $score = $feat-&gt;score();
           $feat-&gt;score($score);
 Function: get/set on score information
 Returns : float
 Args    : none if get, the new value if set
</pre> <h3>frame</h3>
<pre> Title   : frame
 Usage   : my $frame = $feat-&gt;frame();
           $feat-&gt;frame($frame);
 Function: get/set on frame information
 Returns : 0,1,2, '.'
 Args    : none if get, the new value if set
</pre> <h3>primary_tag</h3>
<pre> Title   : primary_tag
 Usage   : my $tag = $feat-&gt;primary_tag();
           $feat-&gt;primary_tag('exon');
 Function: get/set on the primary tag for a feature,
           eg 'exon'
 Returns : a string
 Args    : none
</pre> <h3>source_tag</h3>
<pre> Title   : source_tag
 Usage   : my $tag = $feat-&gt;source_tag();
           $feat-&gt;source_tag('genscan');
 Function: Returns the source tag for a feature,
           eg, 'genscan'
 Returns : a string
 Args    : none
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : my $value = $feat-&gt;has_tag('some_tag');
 Function: Tests whether a feature containings a tag
 Returns : TRUE if the SeqFeature has the tag,
           and FALSE otherwise.
 Args    : The name of a tag
</pre> <h3>add_tag_value</h3>
<pre> Title   : add_tag_value
 Usage   : $feat-&gt;add_tag_value('note',&quot;this is a note&quot;);
 Returns : TRUE on success
 Args    : tag (string) and one or more values (any scalar(s))
</pre> <h3>get_tag_values</h3>
<pre> Title   : get_tag_values
 Usage   : my @values = $feat-&gt;get_tag_values('note');
 Function: Returns a list of all the values stored
           under a particular tag.
 Returns : A list of scalars
 Args    : The name of the tag
</pre> <h3>get_all_tags</h3>
<pre> Title   : get_all_tags
 Usage   : my @tags = $feat-&gt;get_all_tags();
 Function: Get a list of all the tags in a feature
 Returns : An array of tag names
 Args    : none
</pre>
<p># added a sort so that tags will be returned in a predictable order # I still think we should be able to specify a sort function # to the object at some point # -js</p> <h3>remove_tag</h3>
<pre> Title   : remove_tag
 Usage   : $feat-&gt;remove_tag('some_tag');
 Function: removes a tag from this feature
 Returns : the array of values for this tag before removing it
 Args    : tag (string)
</pre> <h3>attach_seq</h3>
<pre> Title   : attach_seq
 Usage   : $feat-&gt;attach_seq($seq);
 Function: Attaches a Bio::Seq object to this feature. This
           Bio::Seq object is for the *entire* sequence: ie
           from 1 to 10000
 Example :
 Returns : TRUE on success
 Args    : a Bio::PrimarySeqI compliant object
</pre> <h3>seq</h3>
<pre> Title   : seq
 Usage   : my $tseq = $feat-&gt;seq();
 Function: returns the truncated sequence (if there) for this
 Example :
 Returns : sub seq (a Bio::PrimarySeqI compliant object) on attached sequence
           bounded by start &amp; end, or undef if there is no sequence attached.
           If the strand is defined and set to -1, the returned sequence is
           the reverse-complement of the region
 Args    : none
</pre> <h3>entire_seq</h3>
<pre> Title   : entire_seq
 Usage   : my $whole_seq = $feat-&gt;entire_seq();
 Function: gives the entire sequence that this seqfeature is attached to
 Example :
 Returns : a Bio::PrimarySeqI compliant object, or undef if there is no
           sequence attached
 Args    :
</pre> <h3>seq_id</h3>
<pre> Title   : seq_id
 Usage   : $feat-&gt;seq_id($newval)
 Function: There are many cases when you make a feature that you
           do know the sequence name, but do not know its actual
           sequence. This is an attribute such that you can store
           the ID (e.g., display_id) of the sequence.
           This attribute should *not* be used in GFF dumping, as
           that should come from the collection in which the seq
           feature was found.
 Returns : value of seq_id
 Args    : newvalue (optional)
</pre> <h3>display_name</h3>
<pre> Title   : display_name
 Usage   : my $featname = $feat-&gt;display_name;
 Function: Implements the display_name() method, which is a human-readable
           name for the feature. 
 Returns : value of display_name (a string)
 Args    : Optionally, on set the new value or undef
</pre> <h2>Methods for implementing Bio::AnnotatableI</h2> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : $feat-&gt;annotation($annot_obj);
 Function: Get/set the annotation collection object for annotating this
           feature.
 Example : 
 Returns : A Bio::AnnotationCollectionI object
 Args    : newvalue (optional)
</pre> <h2>Methods to implement Bio::FeatureHolderI</h2>
<p>This includes methods for retrieving, adding, and removing features. Since this is already a feature, features held by this feature holder are essentially sub-features.</p> <h3>get_SeqFeatures</h3>
<pre> Title   : get_SeqFeatures
 Usage   : my @feats = $feat-&gt;get_SeqFeatures();
 Function: Returns an array of sub Sequence Features
 Returns : An array
 Args    : none
</pre> <h3>add_SeqFeature</h3>
<pre> Title   : add_SeqFeature
 Usage   : $feat-&gt;add_SeqFeature($subfeat);
           $feat-&gt;add_SeqFeature($subfeat,'EXPAND');
 Function: Adds a SeqFeature into the subSeqFeature array.
           With no 'EXPAND' qualifer, subfeat will be tested
           as to whether it lies inside the parent, and throw
           an exception if not.
           If EXPAND is used, the parent's start/end/strand will
           be adjusted so that it grows to accommodate the new
           subFeature
           !IMPORTANT! The coordinates of the subfeature should not be relative
           to the parent feature it is attached to, but relative to the sequence
           the parent feature is located on.
 Returns : nothing
 Args    : An object which has the SeqFeatureI interface
</pre> <h3>remove_SeqFeatures</h3>
<pre> Title   : remove_SeqFeatures
 Usage   : $feat-&gt;remove_SeqFeatures;
 Function: Removes all SeqFeatures
           If you want to remove only a subset of features then remove that 
           subset from the returned array, and add back the rest.
 Example :
 Returns : The array of Bio::SeqFeatureI implementing features that was
           deleted.
 Args    : none
</pre> <h2>GFF-related methods</h2> <h3>gff_format</h3>
<pre> Title   : gff_format
 Usage   : # get:
           my $gffio = $feat-&gt;gff_format();
           # set (change the default version of GFF2):
           $feat-&gt;gff_format(Bio::Tools::GFF-&gt;new(-gff_version =&gt; 1));
 Function: Get/set the GFF format interpreter. This object is supposed to 
           format and parse GFF. See Bio::Tools::GFF for the interface.
           If this method is called as class method, the default for all
           newly created instances will be changed. Otherwise only this
           instance will be affected.
 Example : 
 Returns : a Bio::Tools::GFF compliant object
 Args    : On set, an instance of Bio::Tools::GFF or a derived object.
</pre> <h3>gff_string</h3>
<pre> Title   : gff_string
 Usage   : my $str = $feat-&gt;gff_string;
           my $str = $feat-&gt;gff_string($gff_formatter);
 Function: Provides the feature information in GFF format.
           We override this here from Bio::SeqFeatureI in order to use the
           formatter returned by gff_format().
 Returns : A string
 Args    : Optionally, an object implementing gff_string().
</pre> <h3>slurp_gff_file</h3>
<pre> Title   : slurp_file
 Usage   : my @features = Bio::SeqFeature::Generic::slurp_gff_file(\*FILE);
 Function: Sneaky function to load an entire file as in memory objects.
           Beware of big files.
           This method is deprecated. Use Bio::Tools::GFF instead, which can
           also handle large files.
 Example :
 Returns :
 Args    :
</pre> <h3>_from_gff_string</h3>
<pre> Title   : _from_gff_string
 Usage   :
 Function: Set feature properties from GFF string. 
           This method uses the object returned by gff_format() for the
           actual interpretation of the string. Set a different GFF format
           interpreter first if you need a specific version, like GFF1. (The
           default is GFF2.)
 Example :
 Returns : 
 Args    : a GFF-formatted string
</pre> <h3>_expand_region</h3>
<pre> Title   : _expand_region
 Usage   : $feat-&gt;_expand_region($feature);
 Function: Expand the total region covered by this feature to
           accommodate for the given feature.
           May be called whenever any kind of subfeature is added to this
           feature. add_SeqFeature() already does this.
 Returns : 
 Args    : A Bio::SeqFeatureI implementing object.
</pre> <h3>_parse</h3>
<pre> Title   : _parse
 Usage   :
 Function: Parsing hints
 Example :
 Returns :
 Args    :
</pre> <h3>_tag_value</h3>
<pre> Title   : _tag_value
 Usage   : 
 Function: For internal use only. Convenience method for those tags that
           may only have a single value.
 Returns : The first value under the given tag as a scalar (string)
 Args    : The tag as a string. Optionally, the value on set.
</pre>
