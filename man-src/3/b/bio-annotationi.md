---
title: "Bio::AnnotationI(3)"
name: "bio-annotationi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotationi/"
description: "Bio::AnnotationI – Annotation interface"
---

<p>Bio::AnnotationI – Annotation interface</p> <h2>SYNOPSIS</h2>
<pre><code>  # generally you get AnnotationI's from AnnotationCollectionI's
   foreach $key ( $ac-&gt;get_all_annotation_keys() ) {
       @values = $ac-&gt;get_Annotations($key);
       foreach $value ( @values ) {
          # value is an Bio::AnnotationI, and defines a "as_text" method
          print "Annotation ",$key," stringified value ",$value-&gt;as_text,"\n";
          # you can also use a generic hash_tree method for getting
          # stuff out say into XML format
          $hash_tree = $value-&gt;hash_tree();
       }
   }</code></pre><h2>DESCRIPTION</h2>
<p>Interface all annotations must support. There are two things that each annotation has to support.</p>

<pre>  $annotation-&gt;as_text()
</pre>
<p>Annotations have to support an &quot;as_text&quot; method. This should be a single text string, without newlines representing the annotation, mainly for human readability. It is not aimed at being able to store/represent the annotation.</p>
<p>The second method allows annotations to at least attempt to represent themselves as pure data for storage/display/whatever. The method hash_tree should return an anonymous hash with &quot;XML-like&quot; formatting:</p>

<pre>   $hash = $annotation-&gt;hash_tree();
</pre>
<p>The formatting is as follows.</p>

<pre>  (1) For each key in the hash, if the value is a reference'd array -
  (2) For each element of the array if the value is a object -
          Assume the object has the method &quot;hash_tree&quot;;
  (3) else if the value is a reference to a hash
          Recurse again from point (1)
  (4) else
          Assume the value is a scalar, and handle it directly as text
  (5) else (if not an array) apply rules 2,3 and 4 to value
</pre>
<p>The XML path in tags is represented by the keys taken in the hashes. When arrays are encountered they are all present in the path level of this tag</p>
<p>This is a pretty &quot;natural&quot; representation of an object tree in an XML style, without forcing everything to inherit off some super-generic interface for representing things in the hash.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably <br/> to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   :
 Function: single text string, without newlines representing the
           annotation, mainly for human readability. It is not aimed
           at being able to store/represent the annotation.
 Example :
 Returns : a string
 Args    : none
</pre> <h3>display_text</h3>
<pre> Title   : display_text
 Usage   : my $str = $ann-&gt;display_text();
 Function: returns a string. Unlike as_text(), this method returns a string
           formatted as would be expected for the specific implementation.
           Implementations should allow passing a callback as an argument which
           allows custom text generation; the callback will be passed the
           current implementation.
           Note that this is meant to be used as a simple representation
           of the annotation data but probably shouldn't be used in cases
           where more complex comparisons are needed or where data is
           stored.
 Example :
 Returns : a string
 Args    : [optional] callback
</pre> <h3>hash_tree</h3>
<pre> Title   : hash_tree
 Usage   :
 Function: should return an anonymous hash with &quot;XML-like&quot; formatting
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
</pre>
