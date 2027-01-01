---
title: "Bio::Tree::AnnotatableNode(3)"
name: "bio-tree-annotatablenode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-annotatablenode/"
description: "Bio::Tree::AnnotatableNode – A Tree Node with support for annotation"
---

<p>Bio::Tree::AnnotatableNode – A Tree Node with support for annotation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tree::AnnotatableNode;
    my $nodeA = Bio::Tree::AnnotatableNode-&gt;new();
    my $nodeL = Bio::Tree::AnnotatableNode-&gt;new();
    my $nodeR = Bio::Tree::AnnotatableNode-&gt;new();
    my $node = Bio::Tree::AnnotatableNode-&gt;new();
    $node-&gt;add_Descendents($nodeL);
    $node-&gt;add_Descendents($nodeR);
    print "node is not a leaf \n" if( $node-&gt;is_leaf);
    # $node is-a Bio::AnnotatableI, hence:
    my $ann_coll = $node-&gt;annotation();
    # $ann_coll is-a Bio::AnnotationCollectionI, hence:
    my @all_anns = $ann_coll-&gt;get_Annotations();
    # do something with the annotation objects</code></pre><h2>DESCRIPTION</h2>
<p>Makes a Tree Node with Annotations, suitable for building a Tree. See Bio::Tree::Node for a full list of functionality.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Mira Han</h2>
<p>Email mirhan@indiana.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tree::AnnotatableNode-&gt;new();
 Function: Builds a new Bio::Tree::AnnotatableNode object
 Returns : Bio::Tree::AnnotatableNode
 Args    : -tostring =&gt; code reference to the tostring callback function (optional)
</pre> <h2>Methods for implementing Bio::AnnotatableI</h2> <h3>annotation</h3>
<pre> Title   : annotation
 Usage   : $ann = $node-&gt;annotation or 
           $node-&gt;annotation($ann)
 Function: Gets or sets the annotation
 Returns : Bio::AnnotationCollectionI object
 Args    : None or Bio::AnnotationCollectionI object
See L&lt;Bio::AnnotationCollectionI&gt; and L&lt;Bio::Annotation::Collection&gt;
for more information
</pre> <h2>Methods for implementing tag access through Annotation::SimpleValue</h2> <h3>add_tag_value</h3>
<pre> Title   : add_tag_value
 Usage   : $node-&gt;add_tag_value($tag,$value)
 Function: Adds a tag value to a node 
 Returns : number of values stored for this tag
 Args    : $tag   - tag name
           $value - value to store for the tag
</pre> <h3>remove_tag</h3>
<pre> Title   : remove_tag
 Usage   : $node-&gt;remove_tag($tag)
 Function: Remove the tag and all values for this tag
 Returns : boolean representing success (0 if tag does not exist)
 Args    : $tag - tagname to remove
</pre> <h3>remove_all_tags</h3>
<pre> Title   : remove_all_tags
 Usage   : $node-&gt;remove_all_tags()
 Function: Removes all tags 
 Returns : None
 Args    : None
</pre> <h3>get_all_tags</h3>
<pre> Title   : get_all_tags
 Usage   : my @tags = $node-&gt;get_all_tags()
 Function: Gets all the tag names for this Node
 Returns : Array of tagnames
 Args    : None
</pre> <h3>get_tag_values</h3>
<pre> Title   : get_tag_values
 Usage   : my @values = $node-&gt;get_tag_value($tag)
 Function: Gets the values for given tag ($tag)
 Returns : Array of values or empty list if tag does not exist
 Args    : $tag - tag name
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : $node-&gt;has_tag($tag)
 Function: Boolean test if tag exists in the Node
 Returns : Boolean
 Args    : $tag - tagname
</pre> <h2>Methods for implementing to_string</h2> <h3>to_string_callback</h3>
<pre> Title   : to_string_callback
 Usage   : $node-&gt;to_string_callback(\&amp;func)
 Function: get/set callback for to_string
 Returns : code reference for the to_string callback function
 Args    : \&amp;func - code reference to be set as the callback function
</pre> <h2>Methods for accessing Bio::Seq</h2> <h3>sequence</h3>
<pre> Title   : sequence
 Usage   : $ann = $node-&gt;sequence or 
           $node-&gt;sequence($seq)
 Function: Gets or sets the sequence
 Returns : array reference of Bio::SeqI objects
 Args    : None or Bio::SeqI object
See L&lt;Bio::SeqI&gt; and L&lt;Bio::Seq&gt;
for more information
</pre> <h3>has_sequence</h3>
<pre> Title   : has_sequence
 Usage   : if( $node-&gt;has_sequence) { # do something } 
 Function: tells if node has sequence attached
 Returns : Boolean for whether or not node has Bio::SeqI attached.
 Args    : None
</pre>
