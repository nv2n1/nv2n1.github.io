---
title: "Bio::TreeIO::cluster(3)"
name: "bio-treeio-cluster"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-treeio-cluster/"
description: "Bio::TreeIO::cluster – A TreeIO driver module for parsing Algorithm::Cluster::treecluster() output"
---

<p>Bio::TreeIO::cluster – A TreeIO driver module for parsing Algorithm::Cluster::treecluster() output</p> <h2>SYNOPSIS</h2>
<pre><code>  # do not use this module directly
  use Bio::TreeIO;
  use Algorithm::Cluster;
  my ($result, $linkdist) = Algorithm::Cluster::treecluster(
    distances =&gt; $matrix
  );
  my $treeio = Bio::TreeIO-&gt;new(
    -format   =&gt; 'cluster',
    -result   =&gt;  $result,
    -linkdist =&gt;  $linkdist,
    -labels   =&gt;  $labels
  );
  my $tree = $treeio-&gt;next_tree;</code></pre><h2>DESCRIPTION</h2>
<p>This is a driver module for parsing <b>Algorithm::Cluster::treecluster()</b> output.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Guillaume Rousse</h2>
<p>Email Guillaume-dot-Rousse-at-inria-dot-fr</p> <h2>CONTRIBUTORS</h2>
<p>Jason Stajich - jason-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::TreeIO::cluster-&gt;new();
 Function: Builds a new Bio::TreeIO::cluster object for reading Algorithm::Cluster::treecluster output
 Returns : Bio::TreeIO::cluster
 Args    :-result   =&gt; Algorithm::Cluster result
          -linkdist =&gt; distance between links
          -labels   =&gt; node labels
</pre> <h3>next_tree</h3>
<pre> Title   : next_tree
 Usage   : my $tree = $treeio-&gt;next_tree
 Function: Gets the next tree in the stream
 Returns : Bio::Tree::TreeI
 Args    : none
</pre> <h3>write_tree</h3>
<pre> Title   : write_tree
 Usage   :
 Function: Sorry not possible with this format
 Returns : none
 Args    : none
</pre>
