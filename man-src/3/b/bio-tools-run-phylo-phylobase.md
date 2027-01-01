---
title: "Bio::Tools::Run::Phylo::PhyloBase(3)"
name: "bio-tools-run-phylo-phylobase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tools-run-phylo-phylobase/"
description: "Bio::Tools::Run::Phylo::PhyloBase- base module for phylo wrappers"
---

<p>Bio::Tools::Run::Phylo::PhyloBase- base module for phylo wrappers</p> <h2>SYNOPSIS</h2>
<pre><code>  use base qw(Bio::Tools::Run::Phylo::PhyloBase);</code></pre><h2>DESCRIPTION</h2>
<p>For use by Bio::Tools::Run::Phylo modules as a base in place of Bio::Tools::Run::WrapperBase.</p>
<p>This is based on WrapperBase but provides additional phylo-related private helper subs.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  http://redmine.open-bio.org/projects/bioperl/
</pre> <h2>AUTHOR - Sendu Bala</h2>
<p>Email bix@sendu.me.uk</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>_alignment</h3>
<pre> Title   : _alignment
 Usage   : $aln = $obj-&gt;_alignment()
 Function: Get/set an alignment object, generating one from a file if desired.
 Returns : Bio::Align::AlignI (probably a Bio::SimpleAlign)
 Args    : none to get
           OR filename &amp; input format of the alignment file (latter defaults to
           guess) to set from file
           OR Bio::Align::AlignI to set
</pre> <h3>_write_alignment</h3>
<pre> Title   : _write_alignment
 Usage   : $obj-&gt;_write_alignment()
 Function: Writes the alignment object returned by _alignment() out in the
           desired format to a temp file.
 Returns : filename
 Args    : string to describe format (default 'fasta'), any other options to pass
           to AlignIO
</pre> <h3>_tree</h3>
<pre> Title   : _tree
 Usage   : $tree = $obj-&gt;_tree()
 Function: Get/set a tree object, generating one from a file/database if desired
 Returns : Bio::Tree::TreeI
 Args    : none to get, OR to set:
           OR filename &amp; input format of the tree file (latter defaults to
           guess) to set from file
           OR Bio::Tree::TreeI
           OR Bio::DB::Taxonomy when _alignment() has been set and where
           sequences in the alignment have ids matching species in the taxonomy
           database
</pre> <h3>_write_tree</h3>
<pre> Title   : _write_tree
 Usage   : $obj-&gt;_write_tree()
 Function: Writes the tree object returned by _tree() out in the desired format
           to a temp file.
 Returns : filename
 Args    : string to describe format (default 'newick')
</pre> <h3>_get_seq_names</h3>
<pre> Title   : _get_seq_names
 Usage   : @names = $obj-&gt;_get_seq_names()
 Function: Get all the sequence names (from id()) of the sequenes in the
           alignment.  _alignment() must be set prior to calling this.
 Returns : list of strings (seq ids)
 Args    : none
</pre> <h3>_get_node_names</h3>
<pre> Title   : _get_node_names
 Usage   : @names = $obj-&gt;_get_node_names()
 Function: Get all the node names (from id()) of the nodes in the tree.
           _tree must be set prior to calling this.
 Returns : list of strings (node ids)
 Args    : none
</pre> <h3>_check_names</h3>
<pre> Title   : _check_names
 Usage   : if ($obj-&gt;_check_names) { ... }
 Function: Determine if all sequences in the alignment file have a corresponding
           node in the tree file. _alignment() and _tree() must be set
           prior to calling this.
 Returns : boolean (will also warn about the specific problems when returning
           false)
 Args    : none
</pre>
