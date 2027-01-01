---
title: "Bio::TreeIO::nexus(3)"
name: "bio-treeio-nexus"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-nexus/"
description: "Bio::TreeIO::nexus – A TreeIO driver module for parsing Nexus tree output from PAUP"
---

<p>Bio::TreeIO::nexus – A TreeIO driver module for parsing Nexus tree output from PAUP</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::TreeIO;
  my $in = Bio::TreeIO-&gt;new(-file =&gt; 't/data/cat_tre.tre');
  while( my $tree = $in-&gt;next_tree ) {
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a driver module for parsing PAUP Nexus tree format which basically is just a remapping of trees.</p> <h3>Comments</h3>
<p>The nexus format allows node comments that are placed inside square brackets. Usually the comments (implemented as tags for nodes) are used to give a name for an internal node or record the bootstrap value, but other uses are possible.</p>
<p>The FigTree program by Andrew Rambaut adds various rendering parameters inside comments and flags these comments by starting them with '&amp;!'. The parameters implemented here are 'label' and 'color'.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason-at-open-bio-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Args    : -header    =&gt; boolean  default is true 
                         print/do not print #NEXUS header
           -translate =&gt; boolean default is true
                         print/do not print Node Id translation to a number
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $treeio-&gt;next_tree
 Function: Gets the next tree in the stream
 Returns : Bio::Tree::TreeI
 Args    : none
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   : $treeio-&gt;write_tree($tree);
 Function: Writes a tree onto the stream
 Returns : none
 Args    : Bio::Tree::TreeI
</pre> <h3>header</h3>
<pre> Title   : header
 Usage   : $obj-&gt;header($newval)
 Function: 
 Example : 
 Returns : value of header (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>translate_node</h3>
<pre> Title   : translate_node
 Usage   : $obj-&gt;translate_node($newval)
 Function: 
 Example : 
 Returns : value of translate_node (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre>
