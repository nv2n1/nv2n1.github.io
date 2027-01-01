---
title: "Bio::Tree::Compatible(3)"
name: "bio-tree-compatible"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-compatible/"
description: "Bio::Tree::Compatible – Testing compatibility of phylogenetic trees with nested taxa."
---

<p>Bio::Tree::Compatible – Testing compatibility of phylogenetic trees with nested taxa.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Bio::Tree::Compatible;
  use Bio::TreeIO;
  my $input = Bio::TreeIO-&gt;new('-format' =&gt; 'newick',
                               '-file'   =&gt; 'input.tre');
  my $t1 = $input-&gt;next_tree;
  my $t2 = $input-&gt;next_tree;
  my ($incompat, $ilabels, $inodes) = Bio::Tree::Compatible::is_compatible($t1,$t2);
  if ($incompat) {
    my %cluster1 = %{ Bio::Tree::Compatible::cluster_representation($t1) };
    my %cluster2 = %{ Bio::Tree::Compatible::cluster_representation($t2) };
    print "incompatible trees\n";
    if (scalar(@$ilabels)) {
      foreach my $label (@$ilabels) {
        my $node1 = $t1-&gt;find_node(-id =&gt; $label);
        my $node2 = $t2-&gt;find_node(-id =&gt; $label);
        my @c1 = sort @{ $cluster1{$node1} };
        my @c2 = sort @{ $cluster2{$node2} };
        print "label $label";
        print " cluster"; map { print " ",$_ } @c1;
        print " cluster"; map { print " ",$_ } @c2; print "\n";
      }
    }
    if (scalar(@$inodes)) {
      while (@$inodes) {
        my $node1 = shift @$inodes;
        my $node2 = shift @$inodes;
        my @c1 = sort @{ $cluster1{$node1} };
        my @c2 = sort @{ $cluster2{$node2} };
        print "cluster"; map { print " ",$_ } @c1;
        print " properly intersects cluster";
        map { print " ",$_ } @c2; print "\n";
      }
    }
  } else {
    print "compatible trees\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>NB: This module has exclusively class methods that work on Bio::Tree::TreeI objects. An instance of Bio::Tree::Compatible cannot itself represent a tree, and so typically there is no need to create one.</p>
<p>Bio::Tree::Compatible is a Perl tool for testing compatibility of phylogenetic trees with nested taxa represented as Bio::Tree::Tree objects. It is based on a recent characterization of ancestral compatibility of semi-labeled trees in terms of their cluster representations.</p>
<p>A semi-labeled tree is a phylogenetic tree with some of its internal nodes labeled, and it can represent a classification tree as well as a phylogenetic tree with nested taxa, with labeled internal nodes corresponding to taxa at a higher level of aggregation or nesting than that of their descendents.</p>
<p>Two semi-labeled trees are compatible if their topological restrictions to the common labels are such that for each node label, the smallest clusters containing it in each of the trees coincide and, furthermore, no cluster in one of the trees properly intersects a cluster of the other tree.</p>
<p>Future extensions of Bio::Tree::Compatible include a Bio::Tree::Supertree module for combining compatible phylogenetic trees with nested taxa into a common supertree.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>SEE ALSO</h2>
<ul> <li>Philip Daniel and Charles Semple. Supertree Algorithms for Nested Taxa. In: Olaf R. P. Bininda-Emonds (ed.) Phylogenetic Supertrees: Combining Information to Reveal the Tree of Life, <i>Computational Biology</i>, vol. 4, chap. 7, pp. 151-171. Kluwer (2004).</li> <li>Charles Semple, Philip Daniel, Wim Hordijk, Roderic D. M. Page, and Mike Steel: Supertree Algorithms for Ancestral Divergence Dates and Nested Taxa. Bioinformatics <b>20</b>(15), 2355-2360 (2004).</li> <li>Merce Llabres, Jairo Rocha, Francesc Rossello, and Gabriel Valiente: On the Ancestral Compatibility of Two Phylogenetic Trees with Nested Taxa. J. Math. Biol. <b>53</b>(3), 340-364 (2006).</li>
</ul> <h2>AUTHOR - Gabriel Valiente</h2>
<p>Email valiente@lsi.upc.edu</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods.</p> <h3>postorder_traversal</h3>
<pre> Title   : postorder_traversal
 Usage   : my @nodes = @{ $tree-&gt;postorder_traversal }
 Function: Return list of nodes in postorder
 Returns : reference to array of Bio::Tree::Node
 Args    : none
</pre>
<p>For example, the postorder traversal of the tree &quot;(((A,B)C,D),(E,F,G));&quot; is a reference to an array of nodes with internal_id 0 through 9, because the Newick standard representation for phylogenetic trees is based on a postorder traversal.</p>

<pre>          +---A                    +---0
          |                        |
  +---+---C                +---4---2
  |   |   |                |   |   |
  |   |   +---B            |   |   +---1
  |   |                    |   |
  +   +-------D            9   +-------3
  |                        |
  |     +-----E            |     +-----5
  |     |                  |     |
  +-----+-----F            +-----8-----6
        |                        |
        +-----G                  +-----7
</pre> <h3>cluster_representation</h3>
<pre> Title   : cluster_representation
 Usage   : my %cluster = %{ $tree-&gt;cluster_representation }
 Function: Compute the cluster representation of a tree
 Returns : reference to hash of array of string indexed by
           Bio::Tree::Node
 Args    : none
</pre>
<p>For example, the cluster representation of the tree &quot;(((A,B)C,D),(E,F,G));&quot; is a reference to a hash associating an array of string (descendent labels) to each node, as follows:</p>

<pre>  0 --&gt; [A]
  1 --&gt; [B]
  2 --&gt; [A,B,C]
  3 --&gt; [D]
  4 --&gt; [A,B,C,D]
  5 --&gt; [E]
  6 --&gt; [F]
  7 --&gt; [G]
  8 --&gt; [E,F,G]
  9 --&gt; [A,B,C,D,E,F,G]
</pre> <h3>common_labels</h3>
<pre> Title   : common_labels
 Usage   : my $labels = $tree1-&gt;common_labels($tree2);
 Function: Return set of common node labels
 Returns : Set::Scalar
 Args    : Bio::Tree::Tree
</pre>
<p>For example, the common labels of the tree &quot;(((A,B)C,D),(E,F,G));&quot; and the tree &quot;((A,B)H,E,(J,(K)G)I);&quot; are: &quot;[A,B,E,G]&quot;.</p>

<pre>          +---A                 +---A
          |                     |
  +---+---C             +-------H
  |   |   |             |       |
  |   |   +---B         |       +---B
  |   |                 |
  +   +-------D         +-----------E
  |                     |
  |     +-----E         |   +-------J
  |     |               |   |
  +-----+-----F         +---I
        |                   |
        +-----G             +---G---K
</pre> <h3>topological_restriction</h3>
<pre> Title   : topological_restriction
 Usage   : $tree-&gt;topological_restriction($labels)
 Function: Compute the topological restriction of a tree to a subset
           of node labels
 Returns : Bio::Tree::Tree
 Args    : Set::Scalar
</pre>
<p>For example, the topological restrictions of each of the trees &quot;(((A,B)C,D),(E,F,G));&quot; and &quot;((A,B)H,E,(J,(K)G)I);&quot; to the labels &quot;[A,B,E,G]&quot; are as follows:</p>

<pre>          +---A             +---A
          |                 |
  +---+---+             +---+
  |       |             |   |
  |       +---B         |   +---B
  +                     |
  |       +---E         +-------E
  |       |             |
  +-------+             +---+---G
          |
          +---G
</pre> <h3>is_compatible</h3>
<pre> Title   : is_compatible
 Usage   : $tree1-&gt;is_compatible($tree2)
 Function: Test compatibility of two trees
 Returns : boolean
 Args    : Bio::Tree::Tree
</pre>
<p>For example, the topological restrictions of the trees &quot;(((A,B)C,D),(E,F,G));&quot; and &quot;((A,B)H,E,(J,(K)G)I);&quot; to their common labels, &quot;[A,B,E,G]&quot;, are compatible. The respective cluster representations are as follows:</p>

<pre>  [A]                  [A]
  [B]                  [B]
  [E]                  [E]
  [G]                  [G]
  [A,B]                [A,B]
  [E,G]                [A,B,E,G]
  [A,B,E,G]
</pre>
<p>As a second example, the trees &quot;(A,B);&quot; and &quot;((B)A);&quot; are incompatible. Their respective cluster representations are as follows:</p>

<pre>  [A]                  [B]
  [B]                  [A,B]
  [A,B]
</pre>
<p>The reason is, the smallest cluster containing label &quot;A&quot; is &quot;[A]&quot; in the first tree but &quot;[A,B]&quot; in the second tree.</p>

<pre> +---A         A---B
 |
 +
 |
 +---B
</pre>
<p>As a second example, the trees &quot;(((B,A),C),D);&quot; and &quot;((A,(D,B)),C);&quot; are also incompatible. Their respective cluster representations are as follows:</p>

<pre>  [A]                  [A]
  [B]                  [B]
  [C]                  [C]
  [D]                  [D]
  [A,B]                [B,D]
  [A,B,C]              [A,B,D]
  [A,B,C,D]            [A,B,C,D]
</pre>
<p>The reason is, cluster &quot;[A,B]&quot; properly intersects cluster &quot;[B,D]&quot;. There are further incompatibilities between these trees: &quot;[A,B,C]&quot; properly intersects both &quot;[B,D]&quot; and &quot;[A,B,D]&quot;.</p>

<pre>          +---B             +-------A
          |                 |
      +---+             +---+   +---D
      |   |             |   |   |
  +---+   +---A         |   +---+
  |   |                 +       |
  +   +-------C         |       +---B
  |                     |
  +-----------D         +-----------C
</pre>
