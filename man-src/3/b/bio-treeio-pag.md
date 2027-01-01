---
title: "Bio::TreeIO::pag(3)"
name: "bio-treeio-pag"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-pag/"
description: "Bio::TreeIO::pag – Bio::TreeIO driver for Pagel format"
---

<p>Bio::TreeIO::pag – Bio::TreeIO driver for Pagel format</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::TreeIO;
  my $in = Bio::TreeIO-&gt;new(-format =&gt; 'nexus',
                            -file   =&gt; 't/data/adh.mb_tree.nexus');
  my $out = Bio::TreeIO-&gt;new(-format =&gt; 'pag');
  while( my $tree = $in-&gt;next_tree ) {
    $out-&gt;write_tree($tree);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Convert a Bio::TreeIO to Pagel format. More information here http://www.evolution.reading.ac.uk/index.html</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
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
<pre> Title   : new
 Usage   : my $obj = Bio::TreeIO::pag-&gt;new();
 Function: Builds a new Bio::TreeIO::pag object 
 Returns : an instance of Bio::TreeIO::pag
 Args    : -file/-fh for filename or filehandles
           -name_length for minimum name length (default = 10)
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   :
 Function: Write a tree out in Pagel format
           Some options are only appropriate for bayesianmultistate and
           the simpler output is only proper for discrete
 Returns : none
 Args    : -no_outgroups =&gt; (number)
           -print_header =&gt; 0/1 (leave 0 for discrete, 1 for bayesianms)
           -special_node =&gt; special node - not sure what they wanted to do here
           -keep_outgroup =&gt; 0/1 (keep the outgroup node in the output)
           -outgroup_ancestor =&gt; Bio::Tree::Node (if we want to exclude or include the outgroup this is what we operate on)
           -tree_no       =&gt; a tree number label - only useful for BayesianMultistate
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>name_length</h3>
<pre> Title   : name_length
 Usage   : $self-&gt;name_length(20);
 Function: set minimum taxon name length
 Returns : integer (length of name)
 Args    : integer
</pre>
