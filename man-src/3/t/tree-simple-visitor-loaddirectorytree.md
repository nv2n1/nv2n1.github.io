---
title: "Tree::Simple::Visitor::LoadDirectoryTree(3)"
name: "tree-simple-visitor-loaddirectorytree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-loaddirectorytree/"
description: "Tree::Simple::Visitor::LoadDirectoryTree – A Visitor for loading the contents of a directory into a Tree::Simple object"
---

<p>Tree::Simple::Visitor::LoadDirectoryTree – A Visitor for loading the contents of a directory into a Tree::Simple object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::LoadDirectoryTree;
  # create a Tree::Simple object whose
  # node is path to a directory
  my $tree = Tree::Simple-&gt;new("./");
  # create an instance of our visitor
  my $visitor = Tree::Simple::Visitor::LoadDirectoryTree-&gt;new();
  # set the directory sorting style
  $visitor-&gt;setSortStyle($visitor-&gt;SORT_FILES_FIRST);
  # create node filter to filter
  # out certain files and directories
  $visitor-&gt;setNodeFilter(sub {
      my ($item) = @_;
      return 0 if $item =~ /CVS/;
      return 1;
  });
  # pass the visitor to a Tree::Simple object
  $tree-&gt;accept($visitor);
  # the tree now mirrors the structure of the directory</code></pre><h2>DESCRIPTION</h2>
<p>This visitor can be used to load a directory tree into a Tree::Simple hierarchy.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot; and &quot;setSortStyle&quot; methods to customize its behavior.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are created. The function is given the current directory or file being added to the tree, and it is expected to return either true (1) of false (0) to determine if that directory should be traversed or file added to the tree.</dd> 
<dt><b>setSortStyle ($sort_function)</b></dt> 
<dd>This method accepts a CODE reference as its $sort_function argument and throws an exception if it is not a code reference. This function is used to sort the individual levels of the directory tree right before it is added to the tree being built. The function is passed the current path, followed by the two items being sorted. The reason for passing the path in is so that sorting operations can be performed on the entire path if desired. <p>Two pre-built functions are supplied and described below.</p> </dd>
</dl> <dl> 
<dt><b>SORT_FILES_FIRST</b></dt> 
<dd>This sorting function will sort files before directories, so that files are sorted alphabetically first in the list followed by directories sorted alphabetically. Here is example of how that would look:  <pre>    Tree/
        Simple.pm
        Simple/
            Visitor.pm
            VisitorFactory.pm
            Visitor/
                PathToRoot.pm
    </pre> </dd> 
<dt><b>SORT_DIRS_FIRST</b></dt> 
<dd>This sorting function will sort directories before files, so that directories are sorted alphabetically first in the list followed by files sorted alphabetically. Here is example of how that would look:  <pre>    Tree/
        Simple/
            Visitor/
                PathToRoot.pm
            Visitor.pm
            VisitorFactory.pm
        Simple.pm
    </pre> </dd>
</dl> 
<dl> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise. <p>The node value of the $tree argument (gotten by calling &quot;getNodeValue&quot;) is considered the root directory from which we begin our traversal. We use File::Spec to keep our paths cross-platform, but it is expected that you will feed in a valid path for your OS. If the path either does not exist, or is not a directory, then an exception is thrown.</p> <p>The $tree argument which is passed to &quot;visit&quot; must be a leaf node. This is because this Visitor will create all the sub-nodes for this tree. If the tree is not a leaf, an exception is thrown. We do not require the tree to be a root though, and this Visitor will not affect any nodes above the $tree argument.</p> </dd>
</dl> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
