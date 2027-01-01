---
title: "Bio::TreeIO(3)"
name: "bio-treeio"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio/"
description: "Bio::TreeIO – Parser for Tree files"
---

<p>Bio::TreeIO – Parser for Tree files</p> <h2>SYNOPSIS</h2>
<pre><code>  {
      use Bio::TreeIO;
      my $treeio = Bio::TreeIO-&gt;new(-format =&gt; 'newick',
                                    -file   =&gt; 'globin.dnd');
      while( my $tree = $treeio-&gt;next_tree ) {
                print "Tree is ", $tree-&gt;number_nodes, "\n";
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is the driver module for Tree reading from data streams and flatfiles. This is intended to be able to create Bio::Tree::TreeI objects.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<p>Allen Day &lt;allenday@ucla.edu&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::TreeIO-&gt;new();
 Function: Builds a new Bio::TreeIO object 
 Returns : Bio::TreeIO
 Args    : a hash.  useful keys:
   -format : Specify the format of the file.  Supported formats:
     newick             Newick tree format
     nexus              Nexus tree format
     nhx                NHX tree format
     svggraph           SVG graphical representation of tree
     tabtree            ASCII text representation of tree
     lintree            lintree output format
</pre> <h3>format</h3>
<pre> Title   : format
 Usage   : $format = $obj-&gt;format()
 Function: Get the tree format
 Returns : tree format
 Args    : none
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $treeio-&gt;next_tree;
 Function: Gets the next tree off the stream
 Returns : Bio::Tree::TreeI or undef if no more trees
 Args    : none
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   : $treeio-&gt;write_tree($tree);
 Function: Writes a tree onto the stream
 Returns : none
 Args    : Bio::Tree::TreeI
</pre> <h3>attach_EventHandler</h3>
<pre> Title   : attach_EventHandler
 Usage   : $parser-&gt;attatch_EventHandler($handler)
 Function: Adds an event handler to listen for events
 Returns : none
 Args    : Bio::Event::EventHandlerI
</pre> <h3>_eventHandler</h3>
<pre> Title   : _eventHandler
 Usage   : private
 Function: Get the EventHandler
 Returns : Bio::Event::EventHandlerI
 Args    : none
</pre> <h3>_load_format_module</h3>
<pre> Title   : _load_format_module
 Usage   : *INTERNAL TreeIO stuff*
 Function: Loads up (like use) a module at run time on demand
 Example :
 Returns :
 Args    :
</pre> <h3>_guess_format</h3>
<pre> Title   : _guess_format
 Usage   : $obj-&gt;_guess_format($filename)
 Function:
 Example :
 Returns : guessed format of filename (lower case)
 Args    :
</pre>
