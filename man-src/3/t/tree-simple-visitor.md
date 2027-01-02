---
title: "Tree::Simple::Visitor(3)"
name: "tree-simple-visitor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-simple-visitor/"
description: "Tree::Simple::Visitor – Visitor object for Tree::Simple objects"
---

<p>Tree::Simple::Visitor – Visitor object for Tree::Simple objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tree::Simple;
  use Tree::Simple::Visitor;
  # create a visitor instance
  my $visitor = Tree::Simple::Visitor-&gt;new();
  # create a tree to visit
  my $tree = Tree::Simple-&gt;new(Tree::Simple-&gt;ROOT)
                         -&gt;addChildren(
                             Tree::Simple-&gt;new("1.0"),
                             Tree::Simple-&gt;new("2.0")
                                         -&gt;addChild(
                                             Tree::Simple-&gt;new("2.1.0")
                                             ),
                             Tree::Simple-&gt;new("3.0")
                             );
  # by default this will collect all the
  # node values in depth-first order into
  # our results
  $tree-&gt;accept($visitor);
  # get our results and print them
  print join ", ", $visitor-&gt;getResults();  # prints "1.0, 2.0, 2.1.0, 3.0"
  # for more complex node objects, you can specify
  # a node filter which will be used to extract the
  # information desired from each node
  $visitor-&gt;setNodeFilter(sub {
                my ($t) = @_;
                return $t-&gt;getNodeValue()-&gt;description();
                });
  # NOTE: this object has changed, but it still remains
  # backwards compatible to the older version, see the
  # DESCRIPTION section below for more details</code></pre><h2>DESCRIPTION</h2>
<p>This object has been revised into what I think is more intelligent approach to Visitor objects. This is now a more suitable base class for building your own Visitors. It is also the base class for the visitors found in the <b>Tree::Simple::VisitorFactory</b> distribution, which includes a number of useful pre-built Visitors.</p>
<p>While I have changed a number of things about this module, I have kept it backwards compatible to the old way of using it. So the original example code still works:</p>

<pre>  my @accumulator;
  my $visitor = Tree::Simple::Visitor-&gt;new(sub {
                        my ($tree) = @_;
                        push @accumulator, $tree-&gt;getNodeValue();
                        },
                        Tree::Simple::Visitor-&gt;RECURSIVE);
  $tree-&gt;accept($visitor);
  print join &quot;, &quot;, @accumulator;  # prints &quot;1.0, 2.0, 2.1.0, 3.0&quot;
</pre>
<p>But is better expressed as this:</p>

<pre>  my $visitor = Tree::Simple::Visitor-&gt;new();
  $tree-&gt;accept($visitor);
  print join &quot;, &quot;, $visitor-&gt;getResults();  # prints &quot;1.0, 2.0, 2.1.0, 3.0&quot;
</pre>
<p>This object is still pretty much a wrapper around the Tree::Simple &quot;traverse&quot; method, and can be thought of as a depth-first traversal Visitor object.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new ($func, </b><b>$depth</b><b>)</b></dt> 
<dd>The new style interface means that all arguments to the constructor are now optional. As a means of defining the usage of the old and new, when no arguments are sent to the constructor, it is assumed that the new style interface is being used. In the new style, the $depth is always assumed to be equivalent to &quot;RECURSIVE&quot; and the $func argument can be set with &quot;setNodeFilter&quot; instead. This is the recommended way of doing things now. If you have been using the old way, it is still there, and I will maintain backwards compatibility for a few more version before removing it entirely. If you are using this module (and I do not even know if anyone actually is) you have been warned. Please contact me if this will be a problem. <p>The old style constructor documentation is retained her for reference:</p> <p>The first argument to the constructor is a code reference to a function which expects a <b>Tree::Simple</b> object as its only argument. The second argument is optional, it can be used to set the depth to which the function is applied. If no depth is set, the function is applied to the current <b>Tree::Simple</b> instance. If $depth is set to &quot;CHILDREN_ONLY&quot;, then the function will be applied to the current <b>Tree::Simple</b> instance and all its immediate children. If $depth is set to &quot;RECURSIVE&quot;, then the function will be applied to the current <b>Tree::Simple</b> instance and all its immediate children, and all of their children recursively on down the tree. If no $depth is passed to the constructor, then the function will only be applied to the current <b>Tree::Simple</b> object and none <br/> of its children.</p> </dd> 
<dt><b>includeTrunk ($boolean)</b></dt> 
<dd>Based upon the value of $boolean, this will tell the visitor to collect the trunk of the tree as well. It is defaulted to false (0) in the new style interface, but is defaulted to true (1) in the old style interface.</dd> 
<dt><b>getNodeFilter</b></dt> 
<dd>This method returns the CODE reference set with &quot;setNodeFilter&quot; argument.</dd> 
<dt><b>clearNodeFilter</b></dt> 
<dd>This method clears node filter field.</dd> 
<dt><b>setNodeFilter ($filter_function)</b></dt> 
<dd>This method accepts a CODE reference as its $filter_function argument. This code reference is used to filter the tree nodes as they are collected. This can be used to customize output, or to gather specific information from a more complex tree node. The filter function should accept a single argument, which is the current Tree::Simple object.</dd> 
<dt><b>getResults</b></dt> 
<dd>This method returns the accumulated results of the application of the node filter to the tree.</dd> 
<dt><b>setResults</b></dt> 
<dd>This method should not really be used outside of this class, as it just would not make any sense to. It is included in this class and in this documentation to facilitate subclassing of this class for your own needs. If you desire to clear the results, then you can simply call &quot;setResults&quot; with no argument.</dd> 
<dt><b>visit ($tree)</b></dt> 
<dd>The &quot;visit&quot; method accepts a <b>Tree::Simple</b> and applies the function set in &quot;new&quot; or &quot;setNodeFilter&quot; appropriately. The results of this application can be retrieved with &quot;getResults&quot;</dd>
</dl> <h2>CONSTANTS</h2>
<p>These constants are part of the old-style interface, and therefore will eventually be deprecated.</p>
<dl> 
<dt><b>RECURSIVE</b></dt> 
<dd>If passed this constant in the constructor, the function will be applied recursively down the hierarchy of <b>Tree::Simple</b> objects.</dd> 
<dt><b>CHILDREN_ONLY</b></dt> 
<dd>If passed this constant in the constructor, the function will be applied to the immediate children of the <b>Tree::Simple</b> object.</dd>
</dl> <h2>BUGS</h2>
<p>None that I am aware of. The code is pretty thoroughly tested (see <b>CODE COVERAGE</b> section in <b>Tree::Simple</b>) and is based on an (non-publicly released) module which I had used in production systems for about 2 years without incident. Of course, if you find a bug, let me know, and I will be sure to fix it.</p>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;https://github.com/ronsavage/Tree-Simple/issues&gt;</p> <h2>SEE ALSO</h2>
<p>I have written a set of pre-built Visitor objects, available on CPAN as <b>Tree::Simple::VisitorFactory</b>.</p> <h2>AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/ronsavage/Tree-Simple&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2006 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
