---
title: "Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild(3)"
name: "moose-cookbook-basics-binarytree_builderandlazybuild"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-binarytree_builderandlazybuild/"
description: "Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild – Builder methods and lazy_build"
---

<p>Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild – Builder methods and lazy_build</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package BinaryTree;
  use Moose;
  has 'node' =&gt; (is =&gt; 'rw', isa =&gt; 'Any');
  has 'parent' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_parent',
      weak_ref  =&gt; 1,
  );
  has 'left' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_left',
      lazy      =&gt; 1,
      builder   =&gt; '_build_child_tree',
  );
  has 'right' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_right',
      lazy      =&gt; 1,
      builder   =&gt; '_build_child_tree',
  );
  before 'right', 'left' =&gt; sub {
      my ($self, $tree) = @_;
      $tree-&gt;parent($self) if defined $tree;
  };
  sub _build_child_tree {
      my $self = shift;
      return BinaryTree-&gt;new( parent =&gt; $self );
  }</code></pre><h2>DESCRIPTION</h2>
<p>If you've already read Moose::Cookbook::Basics::BinaryTree_AttributeFeatures, then this example should look very familiar. In fact, all we've done here is replace the attribute's &quot;default&quot; parameter with a &quot;builder&quot;.</p>
<p>In this particular case, the &quot;default&quot; and &quot;builder&quot; options act in exactly the same way. When the &quot;left&quot; or &quot;right&quot; attribute is read, Moose calls the builder method to initialize the attribute.</p>
<p>Note that Moose calls the builder method <i>on the object which has the</i> <i>attribute</i>. Here's an example:</p>

<pre>  my $tree = BinaryTree-&gt;new();
  my $left = $tree-&gt;left();
</pre>
<p>When &quot;$tree-&gt;left()&quot; is called, Moose calls &quot;$tree-&gt;_build_child_tree()&quot; in order to populate the &quot;left&quot; attribute. If we had passed &quot;left&quot; to the original constructor, the builder would not be called.</p>
<p>There are some differences between &quot;default&quot; and &quot;builder&quot;. Notably, a builder is subclassable, and can be composed from a role. See Moose::Manual::Attributes for more details.</p> <h3>The lazy_build shortcut</h3>
<p>The &quot;lazy_build&quot; attribute option can be used as sugar to specify a whole set of attribute options at once:</p>

<pre>  has 'animal' =&gt; (
      is         =&gt; 'ro',
      isa        =&gt; 'Animal',
      lazy_build =&gt; 1,
  );
</pre>
<p>This is a shorthand for:</p>

<pre>  has 'animal' =&gt; (
      is        =&gt; 'ro',
      isa       =&gt; 'Animal',
      required  =&gt; 1,
      lazy      =&gt; 1,
      builder   =&gt; '_build_animal',
      predicate =&gt; 'has_animal',
      clearer   =&gt; 'clear_animal',
  );
</pre>
<p>If your attribute starts with an underscore, Moose is smart and will do the right thing with the &quot;predicate&quot; and &quot;clearer&quot;, making them both start with an underscore. The &quot;builder&quot; method <i>always</i> starts with an underscore.</p>
<p>You can read more about &quot;lazy_build&quot; in Moose::Meta::Attribute</p> <h2>CONCLUSION</h2>
<p>The &quot;builder&quot; option is a more OO-friendly version of the &quot;default&quot; functionality. It also separates the default-generating code into a well-defined method. Sprinkling your attribute definitions with anonymous subroutines can be quite ugly and hard to follow.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
