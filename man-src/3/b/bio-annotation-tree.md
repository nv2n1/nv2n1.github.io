---
title: "Bio::Annotation::Tree(3)"
name: "bio-annotation-tree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-annotation-tree/"
description: "Bio::Annotation::Tree – Provide a tree as an annotation to a Bio::AnnotatableI object"
---

<p>Bio::Annotation::Tree – Provide a tree as an annotation to a Bio::AnnotatableI object</p> <h2>SYNOPSIS</h2>
<pre><code>   # Read a tree and an alignment
   $treeio=Bio::TreeIO-&gt;new(-file=&gt;'foo.dnd', -format=&gt;'newic');
   $tree=$treeio-&gt;next_tree;
   $alnio=Bio::AlignIO-&gt;new(-file=&gt;'foo.aln', -format=&gt;'clustalw');
   $aln=$alnio-&gt;next_aln;
   # Construct a tree annotation
   $ann_tree = Bio::Annotation::Tree-&gt;new (-tree_id  =&gt; 'mytree',
                                           -tree_obj     =&gt; $tree,
                                            );
   # Add the tree annotation to AlignI
   $ac = Bio::Annotation::Collection-&gt;new();
   $ac-&gt;add_Annotation('tree', $ann_tree);
   $aln-&gt;annotation($ac);
   # NOTE &amp; TODO: 
   # The above procedures are sensible only if 
   # the tree is generated from the alignment.  However, 
   # currently no effort has been made to check the consistency
   # between the tree OTU names and the sequence names</code></pre><h2>DESCRIPTION</h2>
<p>Provides a Bio::AnnotationI object which contains a Bio::Tree::TreeI, which can be added to a Bio::AnnotationCollectionI, which in turn be attached to a Bio::AnnotatableI (typically a Bio::AlignI object)</p> <h2>AUTHOR</h2>
<p>Weigang Qiu - weigang at genectr.hunter.cuny.edu</p> <h2>CONTRIBUTORS</h2>
<p>Aaron Mackey Jason Stajich</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a '_'</p> <h2>AnnotationI implementing functions</h2> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   : $ann_tree-&gt;as_text();
 Function: output tree as a string
 Returns : a newic tree file
 Args    : None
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
 Returns : hashrf to tree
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
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h2>Specific accessors for Tree</h2> <h3>tree_id</h3>
<pre> Title   : tree_id
 Usage   : $obj-&gt;tree_id($newval)
 Function: Get/set a name for the tree
 Returns : value of tagname (a scalar)
 Args    : new value (a scalar, optional)
</pre> <h3>tree</h3>
<pre> Title   : tree
 Usage   : $obj-&gt;tree($newval)
 Function: Get/set tree
 Returns : tree ref
 Args    : new value (a tree ref, optional)
</pre>
