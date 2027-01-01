---
title: "Bio::Tree::NodeI(3)"
name: "bio-tree-nodei"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-nodei/"
description: "Bio::Tree::NodeI – Interface describing a Tree Node"
---

<p>Bio::Tree::NodeI – Interface describing a Tree Node</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Tree::NodeI somehow
    # like from a TreeIO
    use Bio::TreeIO;
    # read in a clustalw NJ in phylip/newick format
    my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick', -file =&gt; 'file.dnd');
    my $tree = $treeio-&gt;next_tree; # we'll assume it worked for demo purposes
                                   # you might want to test that it was defined
    my $rootnode = $tree-&gt;get_root_node;
    # process just the next generation
    foreach my $node ( $rootnode-&gt;each_Descendent() ) {
        print "branch len is ", $node-&gt;branch_length, "\n";
    }
    # process all the children
    my $example_leaf_node;
    foreach my $node ( $rootnode-&gt;get_all_Descendents() ) {
        if( $node-&gt;is_Leaf ) { 
            print "node is a leaf ... "; 
            # for example use below
            $example_leaf_node = $node unless defined $example_leaf_node; 
        }
        print "branch len is ", $node-&gt;branch_length, "\n";
    }
    # The ancestor() method points to the parent of a node
    # A node can only have one parent
    my $parent = $example_leaf_node-&gt;ancestor;
    # parent won't likely have an description because it is an internal node
    # but child will because it is a leaf
    print "Parent id: ", $parent-&gt;id," child id: ", 
          $example_leaf_node-&gt;id, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>A NodeI is capable of the basic structure of building a tree and storing the branch length between nodes. The branch length is the length of the branch between the node and its ancestor, thus a root node in a Tree will not typically have a valid branch length.</p>
<p>Various implementations of NodeI may extend the basic functions and allow storing of other information (like attaching a species object or full sequences used to build a tree or alternative sequences). If you don't know how to extend a Bioperl object please ask, happy to help, we would also greatly appreciate contributions with improvements or extensions of the objects back to the Bioperl code base so that others don't have to reinvent your ideas.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Aaron Mackey amackey@virginia.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>add_Descendent</h3>
<pre> Title   : add_Descendent
 Usage   : $node-&gt;add_Descendent($node);
 Function: Adds a descendent to a node
 Returns : number of current descendents for this node
 Args    : Bio::Node::NodeI
</pre> <h3>each_Descendent</h3>
<pre> Title   : each_Descendent
 Usage   : my @nodes = $node-&gt;each_Descendent;
 Function: all the descendents for this Node (but not their descendents 
                                              i.e. not a recursive fetchall)
 Returns : Array of Bio::Tree::NodeI objects
 Args    : none
</pre> <h3>Decorated Interface methods</h3> <h3>get_all_Descendents</h3>
<pre> Title   : get_all_Descendents($sortby)
 Usage   : my @nodes = $node-&gt;get_all_Descendents;
 Function: Recursively fetch all the nodes and their descendents
           *NOTE* This is different from each_Descendent
 Returns : Array or Bio::Tree::NodeI objects
 Args    : $sortby [optional] &quot;height&quot;, &quot;creation&quot;, &quot;alpha&quot;, &quot;revalpha&quot;, 
           or a coderef to be used to sort the order of children nodes.
</pre> <h3>is_Leaf</h3>
<pre> Title   : is_Leaf
 Usage   : if( $node-&gt;is_Leaf ) 
 Function: Get Leaf status
 Returns : boolean
 Args    : none
</pre> <h3>descendent_count</h3>
<pre> Title   : descendent_count
 Usage   : my $count = $node-&gt;descendent_count;
 Function: Counts the number of descendents a node has 
           (and all of their subnodes)
 Returns : integer
 Args    : none
</pre> <h3>to_string</h3>
<pre> Title   : to_string
 Usage   : my $str = $node-&gt;to_string()
 Function: For debugging, provide a node as a string
 Returns : string
 Args    : none
</pre> <h3>height</h3>
<pre> Title   : height
 Usage   : my $len = $node-&gt;height
 Function: Returns the height of the tree starting at this
           node.  Height is the maximum branchlength to get to the tip.
 Returns : The longest length (weighting branches with branch_length) to a leaf
 Args    : none
</pre> <h3>depth</h3>
<pre> Title   : depth
 Usage   : my $len = $node-&gt;depth
 Function: Returns the depth of the tree starting at this
           node.  Depth is the distance from this node to the root.
 Returns : The branch length to the root.
 Args    : none
</pre> <h3>Get/Set methods</h3> <h3>branch_length</h3>
<pre> Title   : branch_length
 Usage   : $obj-&gt;branch_length()
 Function: Get/Set the branch length
 Returns : value of branch_length
 Args    : newvalue (optional)
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $obj-&gt;id($newval)
 Function: The human readable identifier for the node 
 Returns : value of human readable id
 Args    : newvalue (optional)
</pre> <h3>internal_id</h3>
<pre> Title   : internal_id
 Usage   : my $internalid = $node-&gt;internal_id
 Function: Returns the internal unique id for this Node
 Returns : unique id
 Args    : none
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description($newval)
 Function: Get/Set the description string
 Returns : value of description
 Args    : newvalue (optional)
</pre> <h3>bootstrap</h3>
<pre> Title   : bootstrap
 Usage   : $obj-&gt;bootstrap($newval)
 Function: Get/Set the bootstrap value
 Returns : value of bootstrap
 Args    : newvalue (optional)
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : my $node = $node-&gt;ancestor;
 Function: Get/Set the ancestor node pointer for a Node
 Returns : Null if this is top level node
 Args    : none
</pre> <h3>invalidate_height</h3>
<pre> Title   : invalidate_height
 Usage   : private helper method
 Function: Invalidate our cached value of the node height in the tree
 Returns : nothing
 Args    : none
</pre> <h3>Methods for associating Tag/Values with a Node</h3>
<p>These methods associate tag/value pairs with a Node</p> <h3>set_tag_value</h3>
<pre> Title   : set_tag_value
 Usage   : $node-&gt;set_tag_value($tag,$value)
           $node-&gt;set_tag_value($tag,@values)
 Function: Sets a tag value(s) to a node. Replaces old values.
 Returns : number of values stored for this tag
 Args    : $tag   - tag name
           $value - value to store for the tag
</pre> <h3>add_tag_value</h3>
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
 Usage   : my @values = $node-&gt;get_tag_values($tag)
 Function: Gets the values for given tag ($tag)
 Returns : Array of values or empty list if tag does not exist
 Args    : $tag - tag name
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : $node-&gt;has_tag($tag)
 Function: Boolean test if tag exists in the Node
 Returns : Boolean
 Args    : $tag - tagname
</pre> <h3>Helper Functions</h3> <h3>id_output</h3>
<pre> Title   : id_output
 Usage   : my $id = $node-&gt;id_output;
 Function: Return an id suitable for output in format like newick
           so that if it contains spaces or ():; characters it is properly 
           quoted
 Returns : $id string if $node-&gt;id has a value
 Args    : none
</pre>
