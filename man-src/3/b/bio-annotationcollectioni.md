---
title: "Bio::AnnotationCollectionI(3)"
name: "bio-annotationcollectioni"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotationcollectioni/"
description: "Bio::AnnotationCollectionI – Interface for annotation collections"
---

<p>Bio::AnnotationCollectionI – Interface for annotation collections</p> <h2>SYNOPSIS</h2>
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
<p>Annotation Collections are a way of storing a series of &quot;interesting facts&quot; about something. We call an &quot;interesting fact&quot; in Bioperl an Annotation (this differs from a Sequence Feature, which is called a Sequence Feature and may or may not have an Annotation Collection).</p>
<p>A benefit of this approach is that all sorts of simple, interesting observations can be collected, the possibility is endless.</p>
<p>The Bioperl approach is that the &quot;interesting facts&quot; are represented by Bio::AnnotationI objects. The interface Bio::AnnotationI guarantees two methods</p>

<pre>   $obj-&gt;as_text(); # string formatted to display to users
</pre>
<p>and</p>

<pre>   $obj-&gt;hash_tree(); # hash with defined rules for data-orientated discovery
</pre>
<p>The hash_tree method is designed to play well with XML output and other &quot;nested-tag-of-data-values&quot;, think BoulderIO and/or Ace stuff. For more information see Bio::AnnotationI.</p>
<p>Annotations are stored in AnnotationCollections, each Annotation under a different &quot;tag&quot;. The tags allow simple discovery of the available annotations, and in some cases (like the tag &quot;gene_name&quot;) indicate how to interpret the data underneath the tag. The tag is only one tag deep and each tag can have an array of values.</p>
<p>In addition, AnnotationCollections are guaranteed to maintain consistent types of objects under each tag - at least that each object complies to one interface. The &quot;standard&quot; AnnotationCollection insists the following rules are set up:</p>

<pre>  Tag            Object
  ---            ------
  comment        Bio::Annotation::Comment
  dblink         Bio::Annotation::DBLink
  description    Bio::Annotation::SimpleValue
  gene_name      Bio::Annotation::SimpleValue
  ontology_term  Bio::Annotation::OntologyTerm
  reference      Bio::Annotation::Reference
</pre>
<p>These tags are the implict tags that the SeqIO system needs to round-trip GenBank/EMBL/Swissprot.</p>
<p>However, you as a user and us collectively as a community can grow the &quot;standard&quot; tag mapping over time and specifically for a particular area.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>ACCESSOR METHODS</h2>
<p>Use these for Bio::AnnotationI object access.</p> <h3><b>get_all_annotation_keys()</b></h3>
<pre> Usage   : $ac-&gt;get_all_annotation_keys()
 Function: gives back a list of annotation keys, which are simple text strings
 Returns : list of strings
 Args    : none
</pre> <h3><b>get_Annotations()</b></h3>
<pre> Usage   : my @annotations = $collection-&gt;get_Annotations('key')
 Function: Retrieves all the Bio::AnnotationI objects for a specific key
 Returns : list of Bio::AnnotationI - empty if no objects stored for a key
 Args    : string which is key for annotations
</pre> <h3><b>add_Annotation()</b></h3>
<pre> Usage   : $self-&gt;add_Annotation('reference',$object);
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
</pre> <h3><b>remove_Annotations()</b></h3>
<pre> Usage   :
 Function: Remove the annotations for the specified key from this collection.
 Returns : an list of Bio::AnnotationI compliant objects which were stored
           under the given key(s)
 Args    : the key(s) (tag name(s), one or more strings) for which to
           remove annotations (optional; if none given, flushes all
           annotations)
</pre> <h3><b>get_num_of_annotations()</b></h3>
<pre> Usage   : my $count = $collection-&gt;get_num_of_annotations()
 Function: Returns the count of all annotations stored in this collection
 Returns : integer
 Args    : none
</pre>
