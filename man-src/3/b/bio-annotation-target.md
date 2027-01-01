---
title: "Bio::Annotation::Target(3)"
name: "bio-annotation-target"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-target/"
description: "Bio::Annotation::Target – Provides an object which represents a target (ie, a similarity hit) from one object to something in another database"
---

<p>Bio::Annotation::Target – Provides an object which represents a target (ie, a similarity hit) from one object to something in another database</p> <h2>SYNOPSIS</h2>
<pre><code>   $target1 = Bio::Annotation::Target-&gt;new(-target_id  =&gt; 'F321966.1',
                                          -start      =&gt; 1,
                                          -end        =&gt; 200,
                                          -strand     =&gt; 1,   # or -1
                                         );
   # or
   $target2 = Bio::Annotation::Target-&gt;new();
   $target2-&gt;target_id('Q75IM5');
   $target2-&gt;start(7);
   # ... etc ...
   # Target is-a Bio::AnnotationI object, can be added to annotation
   # collections, e.g. the one on features or seqs
   $feat-&gt;annotation-&gt;add_Annotation('Target', $target2);</code></pre><h2>DESCRIPTION</h2>
<p>Provides an object which represents a target (ie, a similarity hit) from one object to something in another database without prescribing what is in the other database</p> <h2>AUTHOR - Scott Cain</h2>
<p>Scott Cain - cain@cshl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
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
</pre> <h2>Specific accessors for Targets</h2> <h3>target_id</h3>
<dl> 
<dt>Usage</dt> 
<dd> <pre>  $obj-&gt;target_id()        #get existing value
  $obj-&gt;target_id($newval) #set new value
    </pre> </dd> 
<dt>Function</dt> 
 
<dt>Returns</dt> 
<dd>value of target_id (a scalar)</dd> 
<dt>Arguments</dt> 
<dd>new value of target_id (to set)</dd>
</dl>
