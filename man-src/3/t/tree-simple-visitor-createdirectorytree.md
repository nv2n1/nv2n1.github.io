---
title: "Tree::Simple::Visitor::CreateDirectoryTree(3)"
name: "tree-simple-visitor-createdirectorytree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor-createdirectorytree/"
description: "Tree::Simple::Visitor::CreateDirectoryTree – A Visitor for create a set of directories and files from a Tree::Simple object"
---

<p>Tree::Simple::Visitor::CreateDirectoryTree – A Visitor for create a set of directories and files from a Tree::Simple object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple::Visitor::CreateDirectoryTree;
  # create a Tree::Simple object which
  # represents a directory hierarchy
  my $tree = Tree::Simple-&gt;new("www/")
                    -&gt;addChildren(
                        Tree::Simple-&gt;new("conf/")
                            -&gt;addChildren(
                                Tree::Simple-&gt;new("startup.pl"),
                                Tree::Simple-&gt;new("httpd.conf")
                            ),
                        Tree::Simple-&gt;new("cgi-bin/"),
                        Tree::Simple-&gt;new("ht_docs/"),
                        Tree::Simple-&gt;new("logs/")
                            -&gt;addChildren(
                                Tree::Simple-&gt;new("error.log"),
                                Tree::Simple-&gt;new("access.log")
                            ),
                    );
  # create an instance of our visitor
  my $visitor = Tree::Simple::Visitor::CreateDirectoryTree-&gt;new();
  # pass the visitor to a Tree::Simple object
  $tree-&gt;accept($visitor);
  # the www/ directory now mirrors the structure of the tree</code></pre><h2>DESCRIPTION</h2>
<p>This visitor can be used to create a set of directories and files from a Tree::Simple object hierarchy.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>There are no arguments to the constructor the object will be in its default state. You can use the &quot;setNodeFilter&quot;, &quot;setFileHandler&quot; and &quot;setDirectoryHandler&quot; methods to customize its behavior.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument and throws an exception if it is not a code reference. This code reference is used to filter the tree nodes as they are used to create the directory tree, it can be basically used as a node pre-processor. An example usage of this might be to enforce the 8.3 naming rules of DOS, or the 32 character limit of older macintoshes.</dd> 
<dt><b>setFileHandler ($file_handler)</b></dt> 
<dd>This method accepts a CODE reference as its $file_handler argument and throws an exception if it is not a CODE reference. This method can be used to create custom file creation behavior. The default behavior is to just create the file and nothing else, but by using this method it is possible to implement some other custom behavior, such as creating a file based on a template. The function is passed the full path of the file to be created (as built by File::Spec).</dd> 
<dt><b>setDirectoryHandler ($dir_handler)</b></dt> 
<dd>This method accepts a CODE reference as its $dir_handler argument and throws an exception if it is not a CODE reference. This method can be used to create custom directory creation behavior. The default behavior is to just create the directory and nothing else, but by using this method it is possible to implement some other custom behavior, such as creating a directory on a remote server. The function is passed the full path of the directory to be created (as built by File::Spec).</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>This is the method that is used by the Tree::Simple &quot;accept&quot; method. It can also be used on its own, it requires the $tree argument to be a Tree::Simple object (or derived from a Tree::Simple object), and will throw and exception otherwise. <p>The tree is processed as follows:</p> </dd>
</dl> <dl> 
<dt>Any node which is not a leaf is considered a directory.</dt> 
<dd>Obviously since files themselves are leaf nodes, this makes sense that non-leaves will be directories.</dd> 
<dt>Any node (including leaf nodes) which ends in either the character &quot;/&quot; or &quot;\&quot; is considered a directory.</dt> 
<dd>I think it is a pretty standard convention to have directory names ending in a separator. The separator itself is stripped off before the directory name is passed to File::Spec where the platform specific directory path is created. This means that it does not matter which one you use, it will be completely cross platform (at least as cross-platform as File::Spec is).</dd> 
<dt>All other nodes are considered to be files.</dt> 

</dl>  <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory&gt;</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple-VisitorFactory/issues&gt;</p> <h2>CODE COVERAGE</h2>
<p>See the <b>CODE COVERAGE</b> section in Tree::Simple::VisitorFactory for more information.</p> <h2>SEE ALSO</h2>
<p>These Visitor classes are all subclasses of <b>Tree::Simple::Visitor</b>, which can be found in the <b>Tree::Simple</b> module, you should refer to that module for more information.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004, 2005 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
