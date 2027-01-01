---
title: "Bio::Annotation::Collection(3)"
name: "bio-annotation-collection"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-collection/"
description: "Bio::Annotation::Collection – Default Perl implementation of AnnotationCollectionI"
---

<p>Bio::Annotation::Collection – Default Perl implementation of AnnotationCollectionI</p> <h2>SYNOPSIS</h2>
<pre><code>   # get an AnnotationCollectionI somehow, eg
   $ac = $seq-&gt;annotation();
   foreach $key ( $ac-&gt;get_all_annotation_keys() ) {
       @values = $ac-&gt;get_Annotations($key);
       foreach $value ( @values ) {
          # value is an Bio::AnnotationI, and defines a "as_text" method
          print "Annotation ",$key," stringified value ",$value-&gt;as_text,"\n";
          # also defined hash_tree method, which allows data orientated
          # access into this object
          $hash = $value-&gt;hash_tree();
       }
   }</code></pre><h2>DESCRIPTION</h2>
<p>Bioperl implementation for Bio::AnnotationCollectionI</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $coll = Bio::Annotation::Collection-&gt;new()
 Function: Makes a new Annotation::Collection object. 
 Returns : Bio::Annotation::Collection
 Args    : none
</pre> <h2>Bio::AnnotationCollectionI implementing methods</h2> <h3>get_all_annotation_keys</h3>
<pre> Title   : get_all_annotation_keys
 Usage   : $ac-&gt;get_all_annotation_keys()
 Function: gives back a list of annotation keys, which are simple text strings
 Returns : list of strings
 Args    : none
</pre> <h3>get_Annotations</h3>
<pre> Title   : get_Annotations
 Usage   : my @annotations = $collection-&gt;get_Annotations('key')
 Function: Retrieves all the Bio::AnnotationI objects for one or more
           specific key(s).
           If no key is given, returns all annotation objects.
           The returned objects will have their tagname() attribute set to
           the key under which they were attached, unless the tagname was
           already set.
 Returns : list of Bio::AnnotationI - empty if no objects stored for a key
 Args    : keys (list of strings) for annotations (optional)
</pre> <h3>get_nested_Annotations</h3>
<pre> Title   : get_nested_Annotations
 Usage   : my @annotations = $collection-&gt;get_nested_Annotations(
                                '-key' =&gt; \@keys,
                                '-recursive =&gt; 1);
 Function: Retrieves all the Bio::AnnotationI objects for one or more
           specific key(s). If -recursive is set to true, traverses the nested 
           annotation collections recursively and returns all annotations 
           matching the key(s).
           If no key is given, returns all annotation objects.
           The returned objects will have their tagname() attribute set to
           the key under which they were attached, unless the tagname was
           already set.
 Returns : list of Bio::AnnotationI - empty if no objects stored for a key
 Args    : -keys      =&gt; arrayref of keys to search for (optional)
           -recursive =&gt; boolean, whether or not to recursively traverse the 
            nested annotations and return annotations with matching keys.
</pre> <h3>get_all_Annotations</h3>
<pre> Title   : get_all_Annotations
 Usage   :
 Function: Similar to get_Annotations, but traverses and flattens nested
           annotation collections. This means that collections in the
           tree will be replaced by their components.
           Keys will not be passed on to nested collections. I.e., if the
           tag name of a nested collection matches the key, it will be
           flattened in its entirety.
           Hence, for un-nested annotation collections this will be identical
           to get_Annotations.
 Example :
 Returns : an array of L&lt;Bio::AnnotationI&gt; compliant objects
 Args    : keys (list of strings) for annotations (optional)
</pre> <h3>get_num_of_annotations</h3>
<pre> Title   : get_num_of_annotations
 Usage   : my $count = $collection-&gt;get_num_of_annotations()
 Function: Returns the count of all annotations stored in this collection 
 Returns : integer
 Args    : none
</pre> <h2>Implementation specific functions - mainly for adding</h2> <h3>add_Annotation</h3>
<pre> Title   : add_Annotation
 Usage   : $self-&gt;add_Annotation('reference',$object);
           $self-&gt;add_Annotation($object,'Bio::MyInterface::DiseaseI');
           $self-&gt;add_Annotation($object);
           $self-&gt;add_Annotation('disease',$object,'Bio::MyInterface::DiseaseI');
 Function: Adds an annotation for a specific key.
           If the key is omitted, the object to be added must provide a value
           via its tagname().
           If the archetype is provided, this and future objects added under
           that tag have to comply with the archetype and will be rejected
           otherwise.
 Returns : none
 Args    : annotation key ('disease', 'dblink', ...)
           object to store (must be Bio::AnnotationI compliant)
           [optional] object archetype to map future storage of object 
                      of these types to
</pre> <h3>remove_Annotations</h3>
<pre> Title   : remove_Annotations
 Usage   :
 Function: Remove the annotations for the specified key from this collection.
 Example :
 Returns : an array Bio::AnnotationI compliant objects which were stored
           under the given key(s)
 Args    : the key(s) (tag name(s), one or more strings) for which to
           remove annotations (optional; if none given, flushes all
           annotations)
</pre> <h3>flatten_Annotations</h3>
<pre> Title   : flatten_Annotations
 Usage   :
 Function: Flattens part or all of the annotations in this collection.
           This is a convenience method for getting the flattened
           annotation for the given keys, removing the annotation for
           those keys, and adding back the flattened array.
           This should not change anything for un-nested collections.
 Example :
 Returns : an array Bio::AnnotationI compliant objects which were stored
           under the given key(s)
 Args    : list of keys (strings) the annotation for which to flatten,
           defaults to all keys if not given
</pre> <h2>Bio::AnnotationI methods implementations</h2>
<pre>   This is to allow nested annotation: you can use a collection as an
   annotation object for an annotation collection.
</pre> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   :
 Function: See L&lt;Bio::AnnotationI&gt;
 Example :
 Returns : a string
 Args    : none
</pre> <h3>display_text</h3>
<pre> Title   : display_text
 Usage   : my $str = $ann-&gt;display_text();
 Function: returns a string. Unlike as_text(), this method returns a string
           formatted as would be expected for te specific implementation.
           One can pass a callback as an argument which allows custom text
           generation; the callback is passed the current instance and any text
           returned
 Example :
 Returns : a string
 Args    : [optional] callback
</pre> <h3>hash_tree</h3>
<pre> Title   : hash_tree
 Usage   :
 Function: See L&lt;Bio::AnnotationI&gt;
 Example :
 Returns : a hash reference
 Args    : none
</pre> <h3>tagname</h3>
<pre> Title   : tagname
 Usage   : $obj-&gt;tagname($newval)
 Function: Get/set the tagname for this annotation value.
           Setting this is optional. If set, it obviates the need to
           provide a tag to Bio::AnnotationCollectionI when adding
           this object. When obtaining an AnnotationI object from the
           collection, the collection will set the value to the tag
           under which it was stored unless the object has a tag
           stored already.
 Example : 
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Backward compatible functions</h2>
<p>Functions put in for backward compatibility with old Bio::Annotation.pm stuff</p> <h3>description</h3>
<pre> Title   : description
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_gene_name</h3>
<pre> Title   : add_gene_name
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>each_gene_name</h3>
<pre> Title   : each_gene_name
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_Reference</h3>
<pre> Title   : add_Reference
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>each_Reference</h3>
<pre> Title   : each_Reference
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_Comment</h3>
<pre> Title   : add_Comment
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>each_Comment</h3>
<pre> Title   : each_Comment
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>add_DBLink</h3>
<pre> Title   : add_DBLink
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>each_DBLink</h3>
<pre> Title   : each_DBLink
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h2>Implementation management functions</h2> <h3>_typemap</h3>
<pre> Title   : _typemap
 Usage   : $obj-&gt;_typemap($newval)
 Function: 
 Example : 
 Returns : value of _typemap
 Args    : newvalue (optional)
</pre>
