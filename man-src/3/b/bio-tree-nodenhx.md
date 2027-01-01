---
title: "Bio::Tree::NodeNHX(3)"
name: "bio-tree-nodenhx"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-tree-nodenhx/"
description: "Bio::Tree::NodeNHX – A Simple Tree Node with support for NHX tags"
---

<p>Bio::Tree::NodeNHX – A Simple Tree Node with support for NHX tags</p> <h2>SYNOPSIS</h2>
<pre><code>    use Bio::Tree::NodeNHX;
    my $nodeA = Bio::Tree::NodeNHX-&gt;new();
    my $nodeL = Bio::Tree::NodeNHX-&gt;new();
    my $nodeR = Bio::Tree::NodeNHX-&gt;new();
    my $node = Bio::Tree::NodeNHX-&gt;new();
    $node-&gt;add_Descendents($nodeL);
    $node-&gt;add_Descendents($nodeR);
    print "node is not a leaf \n" if( $node-&gt;is_leaf);</code></pre><h2>DESCRIPTION</h2>
<p>Makes a Tree Node with NHX tags, suitable for building a Tree. See Bio::Tree::Node for a full list of functionality.</p> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to the Bioperl mailing list. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track of the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Aaron Mackey</h2>
<p>Email amackey@virginia.edu</p> <h2>CONTRIBUTORS</h2>
<p>The NHX (New Hampshire eXtended) format was created by Chris Zmasek, and is described at:</p>

<pre>  http://sourceforge.net/projects/forester-atv/
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre> Title   : new
 Usage   : my $obj = Bio::Tree::NodeNHX-&gt;new();
 Function: Builds a new Bio::Tree::NodeNHX object
 Returns : Bio::Tree::NodeNHX
 Args    : -left          =&gt; pointer to Left descendent (optional)
           -right         =&gt; pointer to Right descenent (optional)
           -branch_length =&gt; branch length [integer] (optional)
           -bootstrap     =&gt; bootstrap value (string)
           -description   =&gt; description of node
           -id            =&gt; unique id for node
           -nhx           =&gt; hashref of NHX tags and values
</pre> <h3>nhx_tag</h3>
<pre> Title   : nhx_tag
 Usage   : my $tag = $nodenhx-&gt;nhx_tag(%tags);
 Function: Set tag-value pairs for NHX nodes
 Returns : none
 Args    : hashref to update the tags/value pairs
           OR 
           with a scalar value update the bootstrap value by default
</pre>
