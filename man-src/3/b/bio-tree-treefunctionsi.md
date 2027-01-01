---
title: "Bio::Tree::TreeFunctionsI(3)"
name: "bio-tree-treefunctionsi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-treefunctionsi/"
description: "Bio::Tree::TreeFunctionsI – Decorated Interface implementing basic Tree exploration methods"
---

<p>Bio::Tree::TreeFunctionsI – Decorated Interface implementing basic Tree exploration methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::TreeIO;
  my $in = Bio::TreeIO-&gt;new(-format =&gt; 'newick', -file =&gt; 'tree.tre');
  my $tree = $in-&gt;next_tree;
  my @nodes = $tree-&gt;find_node('id1');
  if( $tree-&gt;is_monophyletic(-nodes =&gt; \@nodes, -outgroup =&gt; $outnode) ){
   #...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This interface provides a set of implemented Tree functions which only use the defined methods in the TreeI or NodeI interface.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Jason Stajich, Aaron Mackey, Justin Reese</h2>
<p>Email jason-at-bioperl-dot-org Email amackey-at-virginia.edu Email jtr4v-at-virginia.edu</p> <h2>CONTRIBUTORS</h2>
<p>Sendu Bala, bix@sendu.me.uk</p>
<p>Rerooting code was worked on by</p>

<pre>  Daniel Barker d.barker-at-reading.ac.uk
  Ramiro Barrantes Ramiro.Barrantes-at-uvm.edu
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>find_node</h3>
<pre> Title   : find_node
 Usage   : my @nodes = $self-&gt;find_node(-id =&gt; 'node1');
 Function: returns all nodes that match a specific field, by default this
           is id, but different branch_length, 
 Returns : List of nodes which matched search
 Args    : text string to search for
           OR
           -fieldname =&gt; $textstring
</pre> <h3>remove_Node</h3>
<pre> Title   : remove_Node
 Usage   : $tree-&gt;remove_Node($node)
 Function: Removes a node from the tree
 Returns : boolean represent status of success
 Args    : either Bio::Tree::NodeI or string of the node id
</pre> <h3>get_lineage_nodes</h3>
<pre> Title   : get_lineage_nodes
 Usage   : my @nodes = $tree-&gt;get_lineage_nodes($node);
 Function: Given a node or its ID, get its full lineage, i.e. all its ancestors,
           from the root to the most recent ancestor. Only use the node ID as
           input if the nodes have been added to the tree.
 Returns : list of nodes
 Args    : either Bio::Tree::NodeI (or string of the node id)
</pre> <h3>get_lineage_string</h3>
<pre> Title   : get_lineage_string
 Usage   : my $lineage = $tree-&gt;get_lineage_string($node);
 Function: Get the string representation of the full lineage of a node, e.g.
           for the Enterobacteriales node, return
           Bacteria;Proteobacteria;Gammaproteobacteria;Enterobacteriales.
           This method uses get_lineage_nodes internally and therefore inherits
           of all of its caveats.
 Returns : string
 Args    : * either Bio::Tree::NodeI (or string of the node id)
           * an optional separator (default: ';')
</pre> <h3>splice</h3>
<pre> Title   : splice
 Usage   : $tree-&gt;splice(-remove_id =&gt; \@ids);
 Function: Remove all the nodes from a tree that correspond to the supplied
           args, making all the descendents of a removed node the descendents
           of the removed node's ancestor.
           You can ask to explicitly remove certain nodes by using -remove_*,
           remove them conditionally by using -remove_* in combination with
           -keep_*, or remove everything except certain nodes by using only
           -keep_*.
 Returns : n/a
 Args    : just a list of Bio::Tree::NodeI objects to remove, OR
           -key =&gt; value pairs, where -key has the prefix 'remove' or 'keep',
           followed by an underscore, followed by a fieldname (like for the
           method find_node). Value should be a scalar or an array ref of
           scalars (again, like you might supply to find_node).
           So (-remove_id =&gt; [1, 2]) will remove all nodes from the tree that
           have an id() of '1' or '2', while
           (-remove_id =&gt; [1, 2], -keep_id =&gt; [2]) will remove all nodes with
           an id() of '1'.
           (-keep_id =&gt; [2]) will remove all nodes unless they have an id() of
           '2' (note, no -remove_*).
           -preserve_lengths =&gt; 1 : setting this argument will splice out
           intermediate nodes, preserving the original total length between
           the ancestor and the descendants of the spliced node. Undef 
           by default.
</pre> <h3>get_lca</h3>
<pre> Title   : get_lca
 Usage   : get_lca(-nodes =&gt; \@nodes ); OR
           get_lca(@nodes);
 Function: given two or more nodes, returns the lowest common ancestor (aka most
           recent common ancestor)
 Returns : node object or undef if there is no common ancestor
 Args    : -nodes =&gt; arrayref of nodes to test, OR
           just a list of nodes
</pre> <h3>merge_lineage</h3>
<pre> Title   : merge_lineage
 Usage   : merge_lineage($node)
 Function: Merge a lineage of nodes with this tree.
 Returns : true for success, false (and a warning) otherwise
 Args    : Bio::Tree::TreeI with only one leaf, OR
           Bio::Tree::NodeI which has an ancestor
 For example, if we are the tree $tree:
 +---B
 |
 A
 |
 +---C
 and we want to merge the lineage $other_tree:
 A---C---D
 After calling $tree-&gt;merge_lineage($other_tree), $tree looks like:
 +---B
 |
 A
 |
 +---C---D
</pre> <h3>contract_linear_paths</h3>
<pre> Title   : contract_linear_paths
 Usage   : contract_linear_paths()
 Function: Splices out all nodes in the tree that have an ancestor and only one
           descendent.
 Returns : n/a
 Args    : none for normal behaviour, true to dis-regard the ancestor requirement
           and re-root the tree as necessary
 For example, if we are the tree $tree:
             +---E
             |
 A---B---C---D
             |
             +---F
 After calling $tree-&gt;contract_linear_paths(), $tree looks like:
     +---E
     |
 A---D
     |
     +---F
 Instead, $tree-&gt;contract_linear_paths(1) would have given:
 +---E
 |
 D
 |
 +---F
</pre> <h3>is_binary</h3>
<pre>  Example    : is_binary(); is_binary($node);
  Description: Finds if the tree or subtree defined by
               the internal node is a true binary tree
               without polytomies
  Returns    : boolean
  Exceptions : 
  Args       : Internal node Bio::Tree::NodeI, optional
</pre> <h3>force_binary</h3>
<pre> Title   : force_binary
 Usage   : force_binary()
 Function: Forces the tree into a binary tree, splitting branches arbitrarily
           and creating extra nodes as necessary, such that all nodes have
           exactly two or zero descendants.
 Returns : n/a
 Args    : none
 For example, if we are the tree $tree:
 +---G
 |
 +---F
 |
 +---E
 |
 A
 |
 +---D
 |
 +---C
 |
 +---B
 (A has 6 descendants B-G)
 After calling $tree-&gt;force_binary(), $tree looks like:
         +---X
         |
     +---X
     |   |
     |   +---X
     |
 +---X
 |   |
 |   |   +---G
 |   |   |
 |   +---X
 |       |
 |       +---F
 A
 |       +---E
 |       |
 |   +---X
 |   |   |
 |   |   +---D
 |   |
 +---X
     |
     |   +---C
     |   |
     +---X
         |
         +---B
 (Where X are artificially created nodes with ids 'artificial_n', where n is
 an integer making the id unique within the tree)
</pre> <h3>simplify_to_leaves_string</h3>
<pre> Title   : simplify_to_leaves_string
 Usage   : my $leaves_string = $tree-&gt;simplify_to_leaves_string()
 Function: Creates a simple textual representation of the relationship between
           leaves in self. It forces the tree to be binary, so the result may
           not strictly correspond to the tree (if the tree wasn't binary), but
           will be as close as possible. The tree object is not altered. Only
           leaf node ids are output, in a newick-like format.
 Returns : string
 Args    : none
</pre> <h3>distance</h3>
<pre> Title   : distance
 Usage   : distance(-nodes =&gt; \@nodes )
 Function: returns the distance between two given nodes
 Returns : numerical distance
 Args    : -nodes =&gt; arrayref of nodes to test
           or ($node1, $node2)
</pre> <h3>is_monophyletic</h3>
<pre> Title   : is_monophyletic
 Usage   : if( $tree-&gt;is_monophyletic(-nodes =&gt; \@nodes, 
                                      -outgroup =&gt; $outgroup)
 Function: Will do a test of monophyly for the nodes specified
           in comparison to a chosen outgroup
 Returns : boolean
 Args    : -nodes    =&gt; arrayref of nodes to test
           -outgroup =&gt; outgroup to serve as a reference
</pre> <h3>is_paraphyletic</h3>
<pre> Title   : is_paraphyletic
 Usage   : if( $tree-&gt;is_paraphyletic(-nodes =&gt;\@nodes,
                                      -outgroup =&gt; $node) ){ }
 Function: Tests whether or not a given set of nodes are paraphyletic
           (representing the full clade) given an outgroup
 Returns : [-1,0,1] , -1 if the group is not monophyletic
                       0 if the group is not paraphyletic
                       1 if the group is paraphyletic
 Args    : -nodes =&gt; Array of Bio::Tree::NodeI objects which are in the tree
           -outgroup =&gt; a Bio::Tree::NodeI to compare the nodes to
</pre> <h3>reroot</h3>
<pre> Title   : reroot
 Usage   : $tree-&gt;reroot($node);
 Function: Reroots a tree making a new node the root
 Returns : 1 on success, 0 on failure
 Args    : Bio::Tree::NodeI that is in the tree, but is not the current root
</pre> <h3>reroot_at_midpoint</h3>
<pre> Title   : reroot_at_midpoint
 Usage   : $tree-&gt;reroot_at_midpoint($node, $new_root_id);
 Function: Reroots a tree on a new node created halfway between the 
           argument and its ancestor
 Returns : the new midpoint Bio::Tree::NodeIon success, 0 on failure
 Args    : non-root Bio::Tree::NodeI currently in $tree
           scalar string, id for new node (optional)
</pre> <h3>findnode_by_id</h3>
<pre> Title   : findnode_by_id
 Usage   : my $node = $tree-&gt;findnode_by_id($id);
 Function: Get a node by its id (which should be 
           unique for the tree)
 Returns : L&lt;Bio::Tree::NodeI&gt;
 Args    : node id
</pre> <h3>move_id_to_bootstrap</h3>
<pre> Title   : move_id_to_bootstrap
 Usage   : $tree-&gt;move_id_to_bootstrap
 Function: Move internal IDs to bootstrap slot
 Returns : undef
 Args    : undef
</pre> <h3>add_trait</h3>
<pre> Title   : add_trait
 Usage   : my $key = $tree-&gt;add_trait($trait_file, 3);
 Function: Add traits to the leaf nodes of a Bio::Tree:Tree from a file.
           The trait file is a tab-delimited text file and needs to have a
           header line giving names to traits. The first column contains the
           leaf node ids. Subsequent columns contain different trait value sets.
           Single or double quotes are removed from the trait values. Traits
           are added to leaf nodes as a tag named $key using the add_tag_value()
           method. This means that you can retrieve the trait values using the
           get_tag_values() method (see the documentation for Bio::Tree::Node).
 Returns : Trait name (a scalar) on success, undef on failure (for example, if
           the column index requested was too large).
 Args    : * Name of trait file (scalar string).
           * Index of trait file column (scalar int). Note that numbering starts
             at 0. Default: 1 (second column).
           * Ignore missing values. Typically, if a leaf node has no value in
             the trait file, an exception is thrown. If you set this option to
             1, then no trait will be given to the node (no exception thrown).
</pre>
