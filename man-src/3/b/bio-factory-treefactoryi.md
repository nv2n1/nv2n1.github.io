---
title: "Bio::Factory::TreeFactoryI(3)"
name: "bio-factory-treefactoryi"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-factory-treefactoryi/"
description: "Bio::Factory::TreeFactoryI – Factory Interface for getting and writing trees from/to a data stream"
---

<p>Bio::Factory::TreeFactoryI – Factory Interface for getting and writing trees <br/> from/to a data stream</p> <h2>SYNOPSIS</h2>
<pre><code>  # get a $factory from somewhere Bio::TreeIO likely
  my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick', #this is phylip/newick format
                               -file   =&gt; 'file.tre');
  my $treeout = Bio::TreeIO-&gt;new(-format =&gt; 'nexus',
                                -file   =&gt; "&gt;file.nexus");
  # convert tree formats from newick/phylip to nexus
  while(my $tree = $treeio-&gt;next_tree) {
      $treeout-&gt;write_tree($tree);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This interface describes the minimal functions needed to get and write trees from a data stream. It is implemented by the Bio::TreeIO factory.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $factory-&gt;next_tree;
 Function: Get a tree from the factory
 Returns : L&lt;Bio::Tree::TreeI&gt;
 Args    : none
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   : $treeio-&gt;write_tree($tree);
 Function: Writes a tree onto the stream
 Returns : none
 Args    : L&lt;Bio::Tree::TreeI&gt;
</pre>
