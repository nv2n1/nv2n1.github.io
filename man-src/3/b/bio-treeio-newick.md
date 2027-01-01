---
title: "Bio::TreeIO::newick(3)"
name: "bio-treeio-newick"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-newick/"
description: "Bio::TreeIO::newick – parsing and writing of Newick/PHYLIP/New Hampshire format"
---

<p>Bio::TreeIO::newick – parsing and writing of Newick/PHYLIP/New Hampshire format</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this module directly
  use Bio::TreeIO;
  my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick', 
                               -file =&gt; 't/data/LOAD_Ccd1.dnd');
  my $tree = $treeio-&gt;next_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This module handles parsing and writing of Newick/PHYLIP/New Hampshire format.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<p>Title : new Args : -print_count =&gt; boolean default is false <br/> -bootstrap_style =&gt; set the bootstrap style (one of nobranchlength, molphy, traditional) <br/> -order_by =&gt; set the order by sort method</p>
<p>See <b>Bio::Node::Node::each_Descendent()</b></p> <h3>next_tree</h3>
<p>Title : next_tree Usage : my $tree = $treeio-&gt;next_tree Function: Gets the next tree in the stream Returns : Bio::Tree::TreeI Args : none</p> <h3>write_tree</h3>
<p>Title : write_tree Usage : $treeio-&gt;write_tree($tree); Function: Write a tree out to data stream in newick/phylip format Returns : none Args : Bio::Tree::TreeI object</p> <h3>print_tree_count</h3>
<p>Title : print_tree_count Usage : $obj-&gt;print_tree_count($newval) Function: Get/Set flag for printing out the tree count (paml,protml way) Returns : value of print_tree_count (a scalar) Args : on set, new value (a scalar or undef, optional)</p> <h3>bootstrap_style</h3>
<p>Title : bootstrap_style Usage : $obj-&gt;bootstrap_style($newval) Function: A description of how bootstraps and branch lengths are <br/> written, as the ID part of the internal node or else in [] <br/> in the branch length (Molphy-like; I am sure there is a <br/> better name for this but am not sure where to go for some <br/> sort of format documentation)</p>

<pre>           If no branch lengths are requested then no bootstraps are usually
           written (unless someone REALLY wants this functionality...)
           Can take on strings which contain the possible values of
           'nobranchlength'   --&gt; don't draw any branch lengths - this
                                  is helpful if you don't want to have to 
                                  go through and delete branch len on all nodes
           'molphy' --&gt; draw bootstraps (100) like
                                  (A:0.11,B:0.22):0.33[100];
           'traditional' --&gt; draw bootstraps (100) like
                                  (A:0.11,B:0.22)100:0.33;
Returns : value of bootstrap_style (a scalar)
Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>order_by</h3>
<p>Title : order_by Usage : $obj-&gt;order_by($newval) Function: Allow node order to be specified (typically &quot;alpha&quot;) <br/> See <b>Bio::Node::Node::each_Descendent()</b> Returns : value of order_by (a scalar) Args : on set, new value (a scalar or undef, optional)</p>
