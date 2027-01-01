---
title: "Bio::Tree::Node(3)"
name: "bio-tree-node"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-node/"
description: "Bio::Tree::Node – A Simple Tree Node"
---

<p>Bio::Tree::Node – A Simple Tree Node</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tree::Node;
    my $nodeA = Bio::Tree::Node-&gt;new();
    my $nodeL = Bio::Tree::Node-&gt;new();
    my $nodeR = Bio::Tree::Node-&gt;new();
    my $node = Bio::Tree::Node-&gt;new();
    $node-&gt;add_Descendent($nodeL);
    $node-&gt;add_Descendent($nodeR);
    print "node is not a leaf \n" if( $node-&gt;is_leaf);</code></pre><h2>DESCRIPTION</h2>
<p>Makes a Tree Node suitable for building a Tree.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>CONTRIBUTORS</h2>
<p>Aaron Mackey, amackey-at-virginia-dot-edu Sendu Bala, bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tree::Node-&gt;new();
 Function: Builds a new Bio::Tree::Node object
 Returns : Bio::Tree::Node
 Args    : -descendents   =&gt; arrayref of descendents (they will be
                             updated s.t. their ancestor point is this
                             node)
           -branch_length =&gt; branch length [integer] (optional)
           -bootstrap     =&gt; value   bootstrap value (string)
           -description   =&gt; description of node
           -id            =&gt; human readable id for node
</pre> <h3>create_node_on_branch</h3>
<pre> Title   : create_node_on_branch
 Usage   : $node-&gt;create_node_on_branch($at_length)
 Function: Create a node on the ancestral branch of the calling
           object. 
 Example :
 Returns : the created node
 Args    : -POSITION=&gt;$absolute_branch_length_from_caller (default)
           -FRACTION=&gt;$fraction_of_branch_length_from_caller
           -ANNOT=&gt;{ -id =&gt; &quot;the id&quot;, -desc =&gt; &quot;the description&quot; }
           -FORCE, set to allow nodes with zero branch lengths
</pre> <h3>add_Descendent</h3>
<pre> Title   : add_Descendent
 Usage   : $node-&gt;add_Descendent($node);
 Function: Adds a descendent to a node
 Returns : number of current descendents for this node
 Args    : Bio::Node::NodeI
           boolean flag, true if you want to ignore the fact that you are
           adding a second node with the same unique id (typically memory 
           location reference in this implementation).  default is false and 
           will throw an error if you try and overwrite an existing node.
</pre> <h3>each_Descendent</h3>
<pre> Title   : each_Descendent($sortby)
 Usage   : my @nodes = $node-&gt;each_Descendent;
 Function: all the descendents for this Node (but not their descendents
                                              i.e. not a recursive fetchall)
 Returns : Array of Bio::Tree::NodeI objects
 Args    : $sortby [optional] &quot;height&quot;, &quot;creation&quot;, &quot;alpha&quot;, &quot;revalpha&quot;,
           or coderef to be used to sort the order of children nodes.
</pre> <h3>remove_Descendent</h3>
<pre> Title   : remove_Descendent
 Usage   : $node-&gt;remove_Descendent($node_foo);
 Function: Removes a specific node from being a Descendent of this node
 Returns : nothing
 Args    : An array of Bio::Node::NodeI objects which have been previously
           passed to the add_Descendent call of this object.
</pre> <h3>remove_all_Descendents</h3>
<pre> Title   : remove_all_Descendents
 Usage   : $node-&gt;remove_All_Descendents()
 Function: Cleanup the node's reference to descendents and reset
           their ancestor pointers to undef, if you don't have a reference
           to these objects after this call they will be cleaned up - so
           a get_nodes from the Tree object would be a safe thing to do first
 Returns : nothing
 Args    : none
</pre> <h3>get_all_Descendents</h3>
<pre> Title   : get_all_Descendents
 Usage   : my @nodes = $node-&gt;get_all_Descendents;
 Function: Recursively fetch all the nodes and their descendents
           *NOTE* This is different from each_Descendent
 Returns : Array or Bio::Tree::NodeI objects
 Args    : none
</pre> <h3>ancestor</h3>
<pre> Title   : ancestor
 Usage   : $obj-&gt;ancestor($newval)
 Function: Set the Ancestor
 Returns : ancestral node
 Args    : newvalue (optional)
</pre> <h3>branch_length</h3>
<pre> Title   : branch_length
 Usage   : $obj-&gt;branch_length()
 Function: Get/Set the branch length
 Returns : value of branch_length
 Args    : newvalue (optional)
</pre> <h3>bootstrap</h3>
<pre> Title   : bootstrap
 Usage   : $obj-&gt;bootstrap($newval)
 Function: Get/Set the bootstrap value
 Returns : value of bootstrap
 Args    : newvalue (optional)
</pre> <h3>description</h3>
<pre> Title   : description
 Usage   : $obj-&gt;description($newval)
 Function: Get/Set the description string
 Returns : value of description
 Args    : newvalue (optional)
</pre> <h3>id</h3>
<pre> Title   : id
 Usage   : $obj-&gt;id($newval)
 Function: The human readable identifier for the node 
 Returns : value of human readable id
 Args    : newvalue (optional)
</pre>
<p>&quot;A name can be any string of printable characters except blanks, colons, semicolons, parentheses, and square brackets. Because you may want to include a blank in a name, it is assumed that an underscore character (&quot;_&quot;) stands for a blank; any of these in a name will be converted to a blank when it is read in.&quot;</p>
<p>from &lt;http://evolution.genetics.washington.edu/phylip/newicktree.html&gt;</p>
<p>Also note that these objects now support spaces, ();: because we can automatically quote the strings if they contain these characters. The id_output method does this for you so use the <b>id()</b> method to get the raw string while id_output to get the pre-escaped string.</p> <h3>Helper Functions</h3> <h3>id_output</h3>
<pre> Title   : id_output
 Usage   : my $id = $node-&gt;id_output;
 Function: Return an id suitable for output in format like newick
           so that if it contains spaces or ():; characters it is properly 
           quoted
 Returns : $id string if $node-&gt;id has a value
 Args    : none
</pre> <h3>internal_id</h3>
<pre> Title   : internal_id
 Usage   : my $internalid = $node-&gt;internal_id
 Function: Returns the internal unique id for this Node
           (a monotonically increasing number for this in-memory implementation
            but could be a database determined unique id in other 
            implementations)
 Returns : unique id
 Args    : none
</pre> <h3>_creation_id</h3>
<pre> Title   : _creation_id
 Usage   : $obj-&gt;_creation_id($newval)
 Function: a private method signifying the internal creation order
 Returns : value of _creation_id
 Args    : newvalue (optional)
</pre> <h3>Bio::Node::NodeI decorated interface implemented</h3>
<p>The following methods are implemented by Bio::Node::NodeI decorated interface.</p> <h3>is_Leaf</h3>
<pre> Title   : is_Leaf
 Usage   : if( $node-&gt;is_Leaf )
 Function: Get Leaf status
 Returns : boolean
 Args    : none
</pre> <h3>height</h3>
<pre> Title   : height
 Usage   : my $len = $node-&gt;height
 Function: Returns the height of the tree starting at this
           node.  Height is the maximum branchlength to get to the tip.
 Returns : The longest length (weighting branches with branch_length) to a leaf
 Args    : none
</pre> <h3>invalidate_height</h3>
<pre> Title   : invalidate_height
 Usage   : private helper method
 Function: Invalidate our cached value of the node height in the tree
 Returns : nothing
 Args    : none
</pre> <h3>set_tag_value</h3>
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
 Returns : In array context returns an array of values
           or an empty list if tag does not exist.
           In scalar context returns the first value or undef.
 Args    : $tag - tag name
</pre> <h3>has_tag</h3>
<pre> Title   : has_tag
 Usage   : $node-&gt;has_tag($tag)
 Function: Boolean test if tag exists in the Node
 Returns : Boolean
 Args    : $tag - tagname
</pre> <h3>reverse_edge</h3>
<pre> Title   : reverse_edge
 Usage   : $node-&gt;reverse_edge(child);
 Function: makes child be a parent of node
 Requires: child must be a direct descendent of node
 Returns : 1 on success, 0 on failure
 Args    : Bio::Tree::NodeI that is in the tree
</pre>
