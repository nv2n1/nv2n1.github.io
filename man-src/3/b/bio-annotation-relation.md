---
title: "Bio::Annotation::Relation(3)"
name: "bio-annotation-relation"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-relation/"
description: "Bio::Annotation::Relation – Relationship (pairwise) with other objects SeqI and NodeI;"
---

<p>Bio::Annotation::Relation – Relationship (pairwise) with other objects SeqI and NodeI;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Bio::Annotation::Relation;
   use Bio::Annotation::Collection;
   my $col = Bio::Annotation::Collection-&gt;new();
   my $sv = Bio::Annotation::Relation-&gt;new(-type =&gt; "paralogy" -to =&gt; "someSeqI");
   $col-&gt;add_Annotation('tagname', $sv);</code></pre><h2>DESCRIPTION</h2>
<p>Scalar value annotation object</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mira Han</h2>
<p>Email mirhan@indiana.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $sv = Bio::Annotation::Relation-&gt;new();
 Function: Instantiate a new Relation object
 Returns : Bio::Annotation::Relation object
 Args    : -type    =&gt; $type of relation [optional]
           -to     =&gt; $obj which $self is in relation to [optional]
           -tagname  =&gt; $tag to initialize the tagname [optional]
           -tag_term =&gt; ontology term representation of the tag [optional]
</pre> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   : my $text = $obj-&gt;as_text
 Function: return the string &quot;Value: $v&quot; where $v is the value
 Returns : string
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
 Usage   : my $hashtree = $value-&gt;hash_tree
 Function: For supporting the AnnotationI interface just returns the value
           as a hashref with the key 'value' pointing to the value
 Returns : hashrf
 Args    : none
</pre> <h3>tagname</h3>
<pre> Title   : tagname
 Usage   : $obj-&gt;tagname($newval)
 Function: Get/set the tagname for this annotation value.
           Setting this is optional. If set, it obviates the need to
           provide a tag to AnnotationCollection when adding this
           object.
 Example :
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Specific accessors for Relation</h2> <h3>type</h3>
<pre> Title   : type 
 Usage   : $obj-&gt;type($newval)
 Function: Get/Set the type
 Returns : type of relation
 Args    : newtype (optional)
</pre> <h3>to</h3>
<pre> Title   : to
 Usage   : $obj-&gt;to($newval)
 Function: Get/Set the object which $self is in relation to
 Returns : the object which the relation applies to
 Args    : new target object (optional)
</pre> <h3>confidence</h3>
<pre> Title   : confidence
 Usage   : $self-&gt;confidence($newval)
 Function: Gives the confidence value.
 Example :
 Returns : value of confidence
 Args    : newvalue (optional)
</pre> <h3>confidence_type</h3>
<pre> Title   : confidence_type
 Usage   : $self-&gt;confidence_type($newtype)
 Function: Gives the confidence type.
 Example :
 Returns : type of confidence
 Args    : newtype (optional)
</pre> <h3>tag_term</h3>
<pre> Title   : tag_term
 Usage   : $obj-&gt;tag_term($newval)
 Function: Get/set the L&lt;Bio::Ontology::TermI&gt; object representing
           the tag name.
           This is so you can specifically relate the tag of this
           annotation to an entry in an ontology. You may want to do
           this to associate an identifier with the tag, or a
           particular category, such that you can better match the tag
           against a controlled vocabulary.
           This accessor will return undef if it has never been set
           before in order to allow this annotation to stay
           light-weight if an ontology term representation of the tag
           is not needed. Once it is set to a valid value, tagname()
           will actually delegate to the name() of this term.
 Example :
 Returns : a L&lt;Bio::Ontology::TermI&gt; compliant object, or undef
 Args    : on set, new value (a L&lt;Bio::Ontology::TermI&gt; compliant
           object or undef, optional)
</pre>
