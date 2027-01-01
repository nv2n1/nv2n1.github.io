---
title: "Bio::TreeIO::tabtree(3)"
name: "bio-treeio-tabtree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-tabtree/"
description: "Bio::TreeIO::tabtree – A simple output format which displays a tree as an ASCII drawing"
---

<p>Bio::TreeIO::tabtree – A simple output format which displays a tree as an ASCII drawing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::TreeIO;
  my $in = Bio::TreeIO-&gt;new(-file =&gt; 'input', -format =&gt; 'newick');
  my $out = Bio::TreeIO-&gt;new(-file =&gt; '&gt;output', -format =&gt; 'tabtree');
  while( my $tree = $in-&gt;next_tree ) {
      $out-&gt;write_tree($tree);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a made up format just for outputting trees as an ASCII drawing.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Email jason@bioperl.org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::TreeIO::tabtree-&gt;new();
 Function: Builds a new Bio::TreeIO::tabtree object 
 Returns : Bio::TreeIO::tabtree
 Args    :
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   : $treeio-&gt;write_tree($tree);
 Function: Write a tree out to data stream in newick/phylip format
 Returns : none
 Args    : Bio::Tree::TreeI object
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : 
 Function: Sorry not possible with this format
 Returns : none
 Args    : none
</pre>
