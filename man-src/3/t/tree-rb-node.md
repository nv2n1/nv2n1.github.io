---
title: "Tree::RB::Node(3)"
name: "tree-rb-node"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-rb-node/"
description: "Tree::RB::Node – A node class for implementing Red/Black trees"
---

<p>Tree::RB::Node – A node class for implementing Red/Black trees</p> <h2>VERSION</h2>
<p>This document describes Tree::RB::Node version 0.500006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tree::RB;
    my $tree = Tree::RB-&gt;new;
    $tree-&gt;put('France'  =&gt; 'Paris');
    $tree-&gt;put('England' =&gt; 'London');
    my $node = $tree-&gt;delete('France'); # $node is a Tree::RB::Node object
    print $node-&gt;key; # 'France'
    print $node-&gt;val; # 'Paris'</code></pre><h2>DESCRIPTION</h2>
<p>A Tree::RB tree is made up of nodes that are objects of type Tree::RB::Node</p> <h2>INTERFACE</h2>
<p>A Tree::RB::Node object supports the following methods:</p> <h3><b>new()</b></h3>
<p>Creates and returns a new node.</p> <h3>key([KEY])</h3>
<p>Get/set the key of the node. This is what the nodes are sorted by in the tree.</p> <h3>val([VALUE])</h3>
<p>Get/set the value of the node. This can be any scalar.</p> <h3>color([COLOR])</h3>
<p>Get/set the color of the node. Valid colors are the constants RED and BLACK which are exported by Tree::RB::Node::_Constants</p> <h3>parent([PARENT])</h3>
<p>Get/set the parent of the node, which must be another Tree::RB::Node object.</p> <h3>left([NODE])</h3>
<p>Get/set the left child node of the node, which must be another Tree::RB::Node object.</p> <h3>right([NODE])</h3>
<p>Get/set the right child node of the node, which must be another Tree::RB::Node object.</p> <h3><b>min()</b></h3>
<p>Returns the node with the minimal key starting from this node.</p> <h3><b>max()</b></h3>
<p>Returns the node with the maximal key starting from this node.</p> <h3><b>leaf()</b></h3>
<p>Returns the first leaf node found starting from this node, using a depth first, left to right search.</p> <h3><b>successor()</b></h3>
<p>Returns the node with the smallest key larger than this node's key, or &quot;undef&quot; if it is the node with the maximal key.</p> <h3><b>predecessor()</b></h3>
<p>Returns the node with the greatest key smaller than this node's key, or &quot;undef&quot; if it is the node with the minimal key.</p> <h3>as_lol([NODE])</h3>
<p>Returns a list of lists representing the tree whose root is either NODE if NODE is specified, or this node otherwise.</p>
<p>This could be used for printing a tree, as the following snippet shows (this assumes that Tree::DAG_Node is also installed)</p>

<pre>    use strict;
    use Tree::DAG_Node;
    use Tree::RB;
    my $t = Tree::RB-&gt;new;
    foreach (qw/the rain in spain falls mainly in the plains/) {
        $t-&gt;put($_, &quot;${_} val&quot;);
    }
    my $tree = Tree::DAG_Node-&gt;lol_to_tree( $t-&gt;root-&gt;as_lol );
    $, = &quot;\n&quot;;
    print @{ $tree-&gt;draw_ascii_tree };
</pre>
<p>This will print</p>

<pre>                      |
                   &lt;B:rain&gt;
               /-------------------\
               |                   |
             &lt;R:in&gt;             &lt;B:the&gt;
        /-----------\            /------\
        |           |            |      |
    &lt;B:falls&gt;   &lt;B:mainly&gt;   &lt;R:spain&gt; &lt;*&gt;
      /---\    /------\        /---\
      |   |    |      |        |   |
     &lt;*&gt; &lt;*&gt;  &lt;*&gt; &lt;R:plains&gt;  &lt;*&gt; &lt;*&gt;
                    /---\
                    |   |
                   &lt;*&gt; &lt;*&gt;
</pre> <h3>strip([$callback])</h3>
<p>Strips off all nodes under this node. If a callback is specified, it will be called once for each node that is detached, with the detached node as its sole argument.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-tree-rb-node@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Arun Prasad &quot;&lt;arunbear@cpan.org&gt;&quot;</p>
<p>Some documentation has been borrowed from Benjamin Holzman's Tree::RedBlack::Node</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Arun Prasad &quot;&lt;arunbear@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
