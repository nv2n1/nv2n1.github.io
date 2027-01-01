---
title: "Bio::Tree::Tree(3)"
name: "bio-tree-tree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-tree/"
description: "Bio::Tree::Tree – An implementation of the TreeI interface."
---

<p>Bio::Tree::Tree – An implementation of the TreeI interface.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::TreeIO;
    # like from a TreeIO
    my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick', -file =&gt; 'treefile.dnd');
    my $tree = $treeio-&gt;next_tree;
    my @nodes = $tree-&gt;get_nodes;
    my $root = $tree-&gt;get_root_node;</code></pre><h2>DESCRIPTION</h2>
<p>This object holds handles to Nodes which make up a tree.</p> <h2>IMPLEMENTATION NOTE</h2>
<p>This implementation of Bio::Tree::Tree contains Bio::Tree:::NodeI; mainly linked via the root node. As NodeI can potentially contain circular references (as nodes will need to refer to both parent and child nodes), Bio::Tree::Tree will remove those circular references when the object is garbage-collected. This has some side effects; primarily, one must keep the Tree in scope or have at least one reference to it if working with nodes. The fix is to count the references to the nodes and if it is greater than expected retain all of them, but it requires an additional prereq and thus may not be worth the effort. This only shows up in minor edge cases, though (see Bug #2869).</p>
<p>Example of issue:</p>

<pre>  # tree is not assigned to a variable, so passes from memory after
  # root node is passed
  my $root = Bio::TreeIO-&gt;new(-format =&gt; 'newick', -file =&gt; 'foo.txt')-&gt;next_tree
                 -&gt;get_root_node;
  # gets nothing, as all Node links are broken when Tree is garbage-collected above
  my @descendents = $root-&gt;get_all_Descendents;
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Aaron Mackey amackey@virginia.edu Sendu Bala bix@sendu.me.uk Mark A. Jensen maj@fortinbras.us</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tree::Tree-&gt;new();
 Function: Builds a new Bio::Tree::Tree object 
 Returns : Bio::Tree::Tree
 Args    : -root     =&gt; L&lt;Bio::Tree::NodeI&gt; object which is the root
              OR
           -node     =&gt; L&lt;Bio::Tree::NodeI&gt; object from which the root will be
                        determined
 
           -nodelete =&gt; boolean, whether or not to try and cleanup all
                        the nodes when this this tree goes out of scope.
           -id       =&gt; optional tree ID
           -score    =&gt; optional tree score value
</pre> <h3>nodelete</h3>
<pre> Title   : nodelete
 Usage   : $obj-&gt;nodelete($newval)
 Function: Get/Set Boolean whether or not to delete the underlying
           nodes when it goes out of scope.  By default this is false
           meaning trees are cleaned up.
 Returns : boolean
 Args    : on set, new boolean value
</pre> <h3>get_nodes</h3>
<pre> Title   : get_nodes
 Usage   : my @nodes = $tree-&gt;get_nodes()
 Function: Return list of Bio::Tree::NodeI objects
 Returns : array of Bio::Tree::NodeI objects
 Args    : (named values) hash with one value 
           order =&gt; 'b|breadth' first order or 'd|depth' first order
           sortby =&gt; [optional] &quot;height&quot;, &quot;creation&quot;, &quot;alpha&quot;, &quot;revalpha&quot;,
           or coderef to be used to sort the order of children nodes. See L&lt;Bio::Tree::Node&gt; for details
</pre> <h3>get_root_node</h3>
<pre> Title   : get_root_node
 Usage   : my $node = $tree-&gt;get_root_node();
 Function: Get the Top Node in the tree, in this implementation
           Trees only have one top node.
 Returns : Bio::Tree::NodeI object
 Args    : none
</pre> <h3>set_root_node</h3>
<pre> Title   : set_root_node
 Usage   : $tree-&gt;set_root_node($node)
 Function: Set the Root Node for the Tree
 Returns : Bio::Tree::NodeI
 Args    : Bio::Tree::NodeI
</pre> <h3>total_branch_length</h3>
<pre> Title   : total_branch_length
 Usage   : my $size = $tree-&gt;total_branch_length
 Function: Returns the sum of the length of all branches
 Returns : real
 Args    : none
</pre> <h3>subtree_length</h3>
<pre> Title   : subtree_length
 Usage   : my $subtree_size = $tree-&gt;subtree_length($internal_node)
 Function: Returns the sum of the length of all branches in a subtree
           under the node. Calculates the size of the whole tree
           without an argument (but only if root node is defined)
 Returns : real or undef
 Args    : Bio::Tree::NodeI object, defaults to the root node
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : my $id = $tree-&gt;id();
 Function: An id value for the tree
 Returns : scalar
 Args    : [optional] new value to set
</pre> <h3>score</h3>
<pre> Title   : score
 Usage   : $obj-&gt;score($newval)
 Function: Sets the associated score with this tree
           This is a generic slot which is probably best used 
           for log likelihood or other overall tree score
 Returns : value of score
 Args    : newvalue (optional)
</pre> <h3>height</h3>
<pre> Title   : height
 Usage   : my $height = $tree-&gt;height
 Function: Gets the height of tree - this LOG_2($number_nodes)
           WARNING: this is only true for strict binary trees.  The TreeIO
           system is capable of building non-binary trees, for which this
           method will currently return an incorrect value!!
 Returns : integer
 Args    : none
</pre> <h3>number_nodes</h3>
<pre> Title   : number_nodes
 Usage   : my $size = $tree-&gt;number_nodes
 Function: Returns the number of nodes in the tree
 Returns : integer
 Args    : none
</pre> <h3>as_text</h3>
<pre> Title   : as_text
 Usage   : my $tree_as_string = $tree-&gt;as_text($format)
 Function: Returns the tree as a string representation in the 
           desired format, e.g.: 'newick', 'nhx' or 'tabtree' (the default)
 Returns : scalar string
 Args    : format type as specified by Bio::TreeIO
 Note    : This method loads the Bio::TreeIO::$format module
           on the fly, and commandeers the _write_tree_Helper
           routine therein to create the tree string.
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
</pre> <h3>clone</h3>
<pre> Title   : clone
 Alias   : _clone
 Usage   : $tree_copy = $tree-&gt;clone();
           $subtree_copy = $tree-&gt;clone($internal_node);
 Function: Safe tree clone that doesn't segfault
 Returns : Bio::Tree::Tree object
 Args    : [optional] $start_node, Bio::Tree::Node object
</pre>
