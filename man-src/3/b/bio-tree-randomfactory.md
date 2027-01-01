---
title: "Bio::Tree::RandomFactory(3)"
name: "bio-tree-randomfactory"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-randomfactory/"
description: "Bio::Tree::RandomFactory – TreeFactory for generating Random Trees"
---

<p>Bio::Tree::RandomFactory – TreeFactory for generating Random Trees</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tree::RandomFactory
  my @taxonnames;
  my $factory = Bio::Tree::RandomFactory-&gt;new( -taxa =&gt; \@taxonnames,
                                              -maxcount =&gt; 10);
  # or for anonymous samples
  my $factory = Bio::Tree::RandomFactory-&gt;new( -num_taxa =&gt; 6,
                                              -maxcount =&gt; 50);
  my $tree = $factory-&gt;next_tree;</code></pre><h2>DESCRIPTION</h2>
<p>Builds a random tree every time next_tree is called or up to -maxcount times.</p>
<p>This module was originally written for Coalescent simulations see Bio::PopGen::Simulation::Coalescent. I've left the next_tree method intact although it is not generating random trees in the phylogenetic sense. I would be happy for someone to provide alternative implementations which can be used here. As written it will generate random topologies but the branch lengths are built from assumptions in the coalescent and are not appropriate for phylogenetic analyses.</p>
<p>This algorithm is based on the make_tree algorithm from Richard Hudson 1990.</p>
<p>Hudson, R. R. 1990. Gene genealogies and the coalescent <br/> process. Pp. 1-44 in D. Futuyma and J. Antonovics, eds. Oxford <br/> surveys in evolutionary biology. Vol. 7. Oxford University <br/> Press, New York</p>
<p>Sanderson, M ...</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-AT-bioperl.org</p> <h2>CONTRIBUTORS</h2>
<p>Matthew Hahn, &lt;matthew.hahn@duke.edu&gt; Mike Sanderson</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $factory = Bio::Tree::RandomFactory-&gt;new(-samples =&gt; \@samples,
                                                      -maxcount=&gt; $N);
 Function: Initializes a Bio::Tree::RandomFactory object
 Returns : Bio::Tree::RandomFactory
 Args    : -nodetype =&gt; Type of Nodes to create [default Bio::Tree::Node]
           -maxcount =&gt; [optional] Maximum num trees to create
           -randtype =&gt; Type of random trees so far support
               - yule/backward_yule/BY [default]
               - forward_yule/FY
               - birthdeath_forward/BDF
               - birthdeath_backwards/BDB
          ONE of the following must be specified
           -taxa     =&gt; $arrayref of taxa names
           -num_taxa =&gt; integer indicating number of taxa in the tree
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $factory-&gt;next_tree
 Function: Returns a random tree based on the initialized number of nodes
           NOTE: if maxcount is not specified on initialization or
                 set to a valid integer, subsequent calls to next_tree will 
                 continue to return random trees and never return undef
 Returns : Bio::Tree::TreeI object
 Args    : none
</pre> <h3>maxcount</h3>
<pre> Title   : maxcount
 Usage   : $obj-&gt;maxcount($newval)
 Function: 
 Returns : Maxcount value
 Args    : newvalue (optional)
</pre> <h3>reset_tree_count</h3>
<pre> Title   : reset_tree_count
 Usage   : $factory-&gt;reset_tree_count;
 Function: Reset the tree counter
 Returns : none
 Args    : none
</pre> <h3>taxa</h3>
<pre> Title   : taxa
 Usage   : $obj-&gt;taxa($newval)
 Function: Set the leaf node names
 Returns : value of taxa
 Args    : Arrayref of Taxon names
</pre> <h3>num_taxa</h3>
<pre> Title   : num_taxa
 Usage   : $obj-&gt;num_taxa($newval)
 Function: Get the number of Taxa
 Returns : value of num_taxa
 Args    : none
</pre> <h3>random</h3>
<pre> Title   : random
 Usage   : my $rfloat = $node-&gt;random($size)
 Function: Generates a random number between 0 and $size
           This is abstracted so that someone can override and provide their
           own special RNG.  This is expected to be a uniform RNG.
 Returns : Floating point random
 Args    : $maximum size for random number (defaults to 1)
</pre> <h3>random_tree_method</h3>
<pre> Title   : random_tree_method
 Usage   : $obj-&gt;random_tree_method($newval)
 Function: 
 Example : 
 Returns : value of random_tree_method (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>nodetype</h3>
<pre> Title   : nodetype
 Usage   : $obj-&gt;nodetype($newval)
 Function: 
 Example : 
 Returns : value of nodetype (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
