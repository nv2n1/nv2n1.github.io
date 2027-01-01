---
title: "Bio::Annotation::Comment(3)"
name: "bio-annotation-comment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-comment/"
description: "Bio::Annotation::Comment – A comment object, holding text"
---

<p>Bio::Annotation::Comment – A comment object, holding text</p> <h2>SYNOPSIS</h2>
<pre><code>    $comment = Bio::Annotation::Comment-&gt;new();
    $comment-&gt;text("This is the text of this comment");
    $annotation-&gt;add_Annotation('comment', $comment);</code></pre><h2>DESCRIPTION</h2>
<p>A holder for comments in annotations, just plain text. This is a very simple object, and justifiably so.</p> <h2>AUTHOR - Ewan Birney</h2>
<p>Email birney@ebi.ac.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : $comment = Bio::Annotation::Comment-&gt;new( '-text' =&gt; 'some text for this comment');
 Function: This returns a new comment object, optionally with
           text filed
 Example :
 Returns : a Bio::Annotation::Comment object
 Args    : a hash with -text optionally set
</pre> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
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
 Function:
 Example :
 Returns : 
 Args    :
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
</pre> <h2>Specific accessors for Comments</h2> <h3>text</h3>
<pre> Title   : text
 Usage   : $value = $self-&gt;text($newval)
 Function: get/set for the text field. A comment object
           just holds a single string which is accessible through
           this method
 Example : 
 Returns : value of text
 Args    : newvalue (optional)
</pre> <h3>value</h3>
<pre> Title   : value
 Usage   : $value = $self-&gt;value($newval)
 Function: Alias of the 'text' method
 Example :
 Returns : value of text
 Args    : newvalue (optional)
</pre> <h3>type</h3>
<pre> Title   : type
 Usage   : $value = $self-&gt;type($newval)
 Function: get/set for the comment type field.  The comment type
           is normally found as a subfield within comment sections
           in some files, such as SwissProt
 Example : 
 Returns : value of text
 Args    : newvalue (optional)
</pre>
