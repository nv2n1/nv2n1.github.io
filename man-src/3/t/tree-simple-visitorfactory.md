---
title: "Tree::Simple::VisitorFactory(3)"
name: "tree-simple-visitorfactory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitorfactory/"
description: "Tree::Simple::VisitorFactory – A factory object for dispensing Visitor objects"
---

<p>Tree::Simple::VisitorFactory – A factory object for dispensing Visitor objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::VisitorFactory;
  my $tf = Tree::Simple::VisitorFactory-&gt;new();
  my $visitor = $tf-&gt;get("PathToRoot");
  # or call it as a class method
  my $visitor = Tree::Simple::VisitorFactory-&gt;getVisitor("PathToRoot");</code></pre><h2>DESCRIPTION</h2>
<p>This object is really just a factory for dispensing Tree::Simple::Visitor::* objects. It is not required to use this package in order to use all the Visitors, it is just a somewhat convenient way to avoid having to type their long class names.</p>
<p>I considered making this a Singleton, but I did not because I thought that some people might not want that. I know that I am very picky about using Singletons, especially in multiprocess environments like mod_perl, so I implemented the smallest instance I knew how to, and made sure all other methods could be called as class methods too.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Returns an minimal instance of this object, basically just a reference back to the package (literally, see the source if you care).</dd> 
<dt><b>get ($visitor_type)</b></dt> 
<dd>Attempts to load the $visitor_type and returns an instance of it if successful. If no $visitor_type is specified an exception is thrown, if $visitor_type fails to load, and exception is thrown.</dd> 
<dt><b>getVisitor ($visitor_type)</b></dt> 
<dd>This is an alias of &quot;get&quot;.</dd>
</dl> <h2>AVAILABLE VISITORS</h2>
<p>This distribution provides a number of Visitor objects which can be loaded just by giving their name. Below is a description of the available Visitors and a sort description of what they do. I have attempted to classify the Visitors into groups which are related to their use.</p>
<p>This factory will load any module contained inside the <b>Tree::Simple::Visitor::*</b> namespace. Given a name, it will attempt to &quot;require&quot; the module <b>Tree::Simple::Visitor::&lt;</b><b><i>Name</i></b><b>&gt;.pm</b>. This allows others to create Visitors which can be accessed with this factory, without needed to include them in this distribution.</p> <h3>Search/Path Related Visitors</h3>
<dl> 
<dt><b>PathToRoot</b></dt> 
<dd>Given a Tree::Simple object, this Visitor will find the path back to the tree's root node.</dd> 
<dt><b>FindByPath</b></dt> 
<dd>Given a path and Tree::Simple hierarchy, this Visitor will attempt to find the node specified by the path.</dd> 
<dt><b>FindByUID</b></dt> 
<dd>Given a UID and Tree::Simple hierarchy, this Visitor will attempt to find the node with the same UID.</dd> 
<dt><b>FindByNodeValue</b></dt> 
<dd>Given a node value and Tree::Simple hierarchy, this Visitor will attempt to find the node with the same node value.</dd>
</dl> <h3>Traversal Visitors</h3>
<dl> 
<dt><b>BreadthFirstTraversal</b></dt> 
<dd>This implements a breadth-first traversal of a Tree::Simple hierarchy.</dd> 
<dt><b>PostOrderTraversal</b></dt> 
<dd>Post-order traversal is a variation of the depth-first traversal in which the sub-tree's are processed <i>before</i> the parent.</dd> 
<dt><b>PreOrderTraversal</b></dt> 
<dd>Pre-order traversal is a depth-first traversal method in which the sub-tree's are processed <i>after</i> the parent.</dd>
</dl> <h3>FileSystem Visitors</h3>
<dl> 
<dt><b>LoadDirectoryTree</b></dt> 
<dd>This visitor can be used to load a directory tree into a Tree::Simple hierarchy.</dd> 
<dt><b>CreateDirectoryTree</b></dt> 
<dd>This visitor can be used to create a set of directories and files from a Tree::Simple object hierarchy.</dd>
</dl> <h3>Conversion Visitors</h3>
<dl> 
<dt><b>FromNestedArray</b></dt> 
<dd>Given a tree constructed from nested arrays, this Visitor will create the equivalent Tree::Simple hierarchy.</dd> 
<dt><b>ToNestedArray</b></dt> 
<dd>Given a Tree::Simple hierarchy, this Visitor will create the equivalent tree constructed from nested arrays.</dd> 
<dt><b>FromNestedHash</b></dt> 
<dd>Given a tree constructed from nested hashs, this Visitor will create the equivalent Tree::Simple hierarchy.</dd> 
<dt><b>ToNestedHash</b></dt> 
<dd>Given a Tree::Simple hierarchy, this Visitor will create the equivalent tree constructed from nested hashes.</dd>
</dl> <h3>Reflective Visitors</h3>
<dl> 
<dt><b>LoadClassHierarchy</b></dt> 
<dd>Given a class name or instance, this Visitor will create a Tree::Simple hierarchy which models the classes inheritance hierarchy.</dd>
</dl> <h3>Misc. Visitors</h3>
<dl> 
<dt><b>GetAllDescendents</b></dt> 
<dd>Given a Tree::Simple instance this Visitor will return all the descendents recursively on down the hierarchy.</dd> 
<dt><b>Sort</b></dt> 
<dd>This implements a multi-level sort of a Tree::Simple hierarchy.</dd> 
<dt><b>VariableDepthClone</b></dt> 
<dd>A Visitor for cloning parts of Tree::Simple hierarchy</dd>
</dl> <h2>BUGS</h2>
<p>None that I am aware of. Of course, if you find a bug, let me know, and I will be sure to fix it.</p> <h2>CODE COVERAGE</h2>
<p>I use <b>Devel::Cover</b> to test the code coverage of my tests, below is the <b>Devel::Cover</b> report on this module test suite.</p>

<pre> -------------------------------------------- ------ ------ ------ ------ ------ ------ ------
 File                                           stmt branch   cond    sub    pod   time  total
 -------------------------------------------- ------ ------ ------ ------ ------ ------ ------
 Tree/Simple/VisitorFactory.pm                 100.0  100.0    n/a  100.0  100.0    0.4  100.0
 Tree/Simple/Visitor/BreadthFirstTraversal.pm  100.0  100.0   66.7  100.0  100.0    2.5   96.3
 Tree/Simple/Visitor/PostOrderTraversal.pm     100.0  100.0   77.8  100.0  100.0    1.7   96.3
 Tree/Simple/Visitor/PreOrderTraversal.pm      100.0    n/a   33.3  100.0  100.0    0.7   90.5
 Tree/Simple/Visitor/CreateDirectoryTree.pm    100.0   85.7   86.7  100.0  100.0    3.4   95.8
 Tree/Simple/Visitor/LoadClassHierarchy.pm     100.0   73.1   33.3  100.0  100.0    4.9   89.2
 Tree/Simple/Visitor/LoadDirectoryTree.pm      100.0   89.3   85.2  100.0  100.0   26.1   94.7
 Tree/Simple/Visitor/FindByNodeValue.pm        100.0  100.0   86.7  100.0  100.0    3.1   98.3
 Tree/Simple/Visitor/FindByPath.pm             100.0  100.0   66.7  100.0  100.0    1.2   97.9
 Tree/Simple/Visitor/FindByUID.pm              100.0  100.0   86.7  100.0  100.0    2.9   98.3
 Tree/Simple/Visitor/GetAllDescendents.pm      100.0  100.0   77.8  100.0  100.0    2.3   97.1
 Tree/Simple/Visitor/PathToRoot.pm             100.0   87.5   75.0  100.0  100.0    0.8   95.1
 Tree/Simple/Visitor/Sort.pm                   100.0  100.0   77.8  100.0  100.0    8.8   98.1
 Tree/Simple/Visitor/ToNestedArray.pm          100.0  100.0   66.7  100.0  100.0    1.5   96.5
 Tree/Simple/Visitor/ToNestedHash.pm           100.0  100.0   66.7  100.0  100.0    1.4   96.5
 Tree/Simple/Visitor/FromNestedArray.pm        100.0   94.4   81.8  100.0  100.0    8.1   96.6
 Tree/Simple/Visitor/FromNestedHash.pm         100.0   91.7   77.8  100.0  100.0    4.8   95.9
 Tree/Simple/Visitor/VariableDepthClone.pm     100.0  100.0   66.7  100.0  100.0   25.5   97.3
 -------------------------------------------- ------ ------ ------ ------ ------ ------ ------
 Total                                         100.0   93.8   76.3  100.0  100.0  100.0   96.1
 -------------------------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>SEE ALSO</h2>
<p>These Visitor classes are meant to work with Tree::Simple hierarchies, you should refer to that module for more information.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p>
<p>Ron Savage &lt;ron@savage.net.au&gt; has taken over maintenance as of V 0.11.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
