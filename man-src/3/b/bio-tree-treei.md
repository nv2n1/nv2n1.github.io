---
title: "Bio::Tree::TreeI(3)"
name: "bio-tree-treei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-treei/"
description: "Bio::Tree::TreeI – A Tree object suitable for lots of things, designed originally for Phylogenetic Trees."
---

<p>Bio::Tree::TreeI – A Tree object suitable for lots of things, designed <br/> originally for Phylogenetic Trees.</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a Bio::Tree::TreeI somehow
  # like from a TreeIO
  my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick', -file =&gt; 'treefile.dnd');
  my $tree   = $treeio-&gt;next_tree;
  my @nodes  = $tree-&gt;get_nodes;
  my @leaves = $tree-&gt;get_leaf_nodes;
  my $root   = $tree-&gt;get_root_node;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds a pointer to the Root of a Tree which is a Bio::Tree::NodeI.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich</h2>
<p>Email jason@bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Aaron Mackey, amackey@virginia.edu Elia Stupka, elia@fugu-sg.org Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>get_nodes</h3>
<pre> Title   : get_nodes
 Usage   : my @nodes = $tree-&gt;get_nodes()
 Function: Return list of Tree::NodeI objects
 Returns : array of Tree::NodeI objects
 Args    : (named values) hash with one value 
           order =&gt; 'b|breadth' first order or 'd|depth' first order
</pre> <h3>get_root_node</h3>
<pre> Title   : get_root_node
 Usage   : my $node = $tree-&gt;get_root_node();
 Function: Get the Top Node in the tree, in this implementation
           Trees only have one top node.
 Returns : Bio::Tree::NodeI object
 Args    : none
</pre> <h3>number_nodes</h3>
<pre> Title   : number_nodes
 Usage   : my $size = $tree-&gt;number_nodes
 Function: Find the number of nodes in the tree.
 Returns : int
 Args    : none
</pre> <h3>total_branch_length</h3>
<pre> Title   : total_branch_length
 Usage   : my $size = $tree-&gt;total_branch_length
 Function: Returns the sum of the length of all branches
 Returns : integer
 Args    : none
</pre> <h3>height</h3>
<pre> Title   : height
 Usage   : my $height = $tree-&gt;height
 Function: Gets the height of tree - this LOG_2($number_nodes)
           WARNING: this is only true for strict binary trees.  The TreeIO
           system is capable of building non-binary trees, for which this
           method will currently return an incorrect value!!
 Returns : integer
 Args    : none
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : my $id = $tree-&gt;id();
 Function: An id value for the tree
 Returns : scalar
 Args    :
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $obj-&gt;score($newval)
 Function: Sets the associated score with this tree
           This is a generic slot which is probably best used 
           for log likelihood or other overall tree score
 Returns : value of score
 Args    : newvalue (optional)
</pre> <h3>get_leaf_nodes</h3>
<pre> Title   : get_leaf_nodes
 Usage   : my @leaves = $tree-&gt;get_leaf_nodes()
 Function: Returns the leaves (tips) of the tree
 Returns : Array of Bio::Tree::NodeI objects
 Args    : none
</pre> <h3>Methods for associating Tag/Values with a Tree</h3>
<p>These methods associate tag/value pairs with a Tree</p> <h3>set_tag_value</h3>
<pre> Title   : set_tag_value
 Usage   : $tree-&gt;set_tag_value($tag,$value)
           $tree-&gt;set_tag_value($tag,@values)
 Function: Sets a tag value(s) to a tree. Replaces old values.
 Returns : number of values stored for this tag
 Args    : $tag   - tag name
           $value - value to store for the tag
</pre> <h3>add_tag_value</h3>
<pre> Title   : add_tag_value
 Usage   : $tree-&gt;add_tag_value($tag,$value)
 Function: Adds a tag value to a tree 
 Returns : number of values stored for this tag
 Args    : $tag   - tag name
           $value - value to store for the tag
</pre> <h3>remove_tag</h3>
<pre> Title   : remove_tag
 Usage   : $tree-&gt;remove_tag($tag)
 Function: Remove the tag and all values for this tag
 Returns : boolean representing success (0 if tag does not exist)
 Args    : $tag - tagname to remove
</pre> <h3>remove_all_tags</h3>
<pre> Title   : remove_all_tags
 Usage   : $tree-&gt;remove_all_tags()
 Function: Removes all tags 
 Returns : None
 Args    : None
</pre> <h3>get_all_tags</h3>
<pre> Title   : get_all_tags
 Usage   : my @tags = $tree-&gt;get_all_tags()
 Function: Gets all the tag names for this Tree
 Returns : Array of tagnames
 Args    : None
</pre> <h3>get_tag_values</h3>
<pre> Title   : get_tag_values
 Usage   : my @values = $tree-&gt;get_tag_values($tag)
 Function: Gets the values for given tag ($tag)
 Returns : Array of values or empty list if tag does not exist
 Args    : $tag - tag name
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : $tree-&gt;has_tag($tag)
 Function: Boolean test if tag exists in the Tree
 Returns : Boolean
 Args    : $tag - tagname
</pre>
