---
title: "Moose::Cookbook::Basics::BinaryTree_AttributeFeatures(3)"
name: "moose-cookbook-basics-binarytree_attributefeatures"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-binarytree_attributefeatures/"
description: "Moose::Cookbook::Basics::BinaryTree_AttributeFeatures – Demonstrates various attribute features including lazy, predicates, weak refs, and more"
---

<p>Moose::Cookbook::Basics::BinaryTree_AttributeFeatures – Demonstrates various attribute features including lazy, predicates, weak refs, and more</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package BinaryTree;
  use Moose;
  has 'node' =&gt; ( is =&gt; 'rw', isa =&gt; 'Any' );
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
      default   =&gt; sub { BinaryTree-&gt;new( parent =&gt; $_[0] ) },
      trigger   =&gt; \&amp;_set_parent_for_child
  );
  has 'right' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_right',
      lazy      =&gt; 1,
      default   =&gt; sub { BinaryTree-&gt;new( parent =&gt; $_[0] ) },
      trigger   =&gt; \&amp;_set_parent_for_child
  );
  sub _set_parent_for_child {
      my ( $self, $child ) = @_;
      confess "You cannot insert a tree which already has a parent"
          if $child-&gt;has_parent;
      $child-&gt;parent($self);
  }</code></pre><h2>DESCRIPTION</h2>
<p>This recipe shows how various advanced attribute features can be used to create complex and powerful behaviors. In particular, we introduce a number of new attribute options, including &quot;predicate&quot;, &quot;lazy&quot;, and &quot;trigger&quot;.</p>
<p>The example class is a classic binary tree. Each node in the tree is itself an instance of &quot;BinaryTree&quot;. It has a &quot;node&quot;, which holds some arbitrary value. It has &quot;right&quot; and &quot;left&quot; attributes, which refer to its child trees, and a &quot;parent&quot;.</p>
<p>Let's take a look at the &quot;node&quot; attribute:</p>

<pre>  has 'node' =&gt; ( is =&gt; 'rw', isa =&gt; 'Any' );
</pre>
<p>Moose generates a read-write accessor for this attribute. The type constraint is &quot;Any&quot;, which literally means it can contain anything.</p>
<p>We could have left out the &quot;isa&quot; option, but in this case, we are including it for the benefit of other programmers, not the computer.</p>
<p>Next, let's move on to the &quot;parent&quot; attribute:</p>

<pre>  has 'parent' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_parent',
      weak_ref  =&gt; 1,
  );
</pre>
<p>Again, we have a read-write accessor. This time, the &quot;isa&quot; option says that this attribute must always be an instance of &quot;BinaryTree&quot;. In the second recipe, we saw that every time we create a Moose-based class, we also get a corresponding class type constraint.</p>
<p>The &quot;predicate&quot; option is new. It creates a method which can be used to check whether or not a given attribute has been initialized. In this case, the method is named &quot;has_parent&quot;.</p>
<p>This brings us to our last attribute option, &quot;weak_ref&quot;. Since &quot;parent&quot; is a circular reference (the tree in &quot;parent&quot; should already have a reference to this one, in its &quot;left&quot; or &quot;right&quot; attribute), we want to make sure that we weaken the reference to avoid memory leaks. If &quot;weak_ref&quot; is true, it alters the accessor function so that the reference is weakened when it is set.</p>
<p>Finally, we have the &quot;left&quot; and &quot;right&quot; attributes. They are essentially identical except for their names, so we'll just look at &quot;left&quot;:</p>

<pre>  has 'left' =&gt; (
      is        =&gt; 'rw',
      isa       =&gt; 'BinaryTree',
      predicate =&gt; 'has_left',
      lazy      =&gt; 1,
      default   =&gt; sub { BinaryTree-&gt;new( parent =&gt; $_[0] ) },
      trigger   =&gt; \&amp;_set_parent_for_child
  );
</pre>
<p>There are three new options here, &quot;lazy&quot;, &quot;default&quot;, and &quot;trigger&quot;. The &quot;lazy&quot; and &quot;default&quot; options are linked. In fact, you cannot have a &quot;lazy&quot; attribute unless it has a &quot;default&quot; (or a &quot;builder&quot;, but we'll cover that later). If you try to make an attribute lazy without a default, class creation will fail with an exception. (2)</p>
<p>In the second recipe the <b>BankAccount</b>'s &quot;balance&quot; attribute had a default value of 0. Given a non-reference, Perl copies the <i>value</i>. However, given a reference, it does not do a deep clone, instead simply copying the reference. If you just specified a simple reference for a default, Perl would create it once and it would be shared by all objects with that attribute.</p>
<p>As a workaround, we use an anonymous subroutine to generate a new reference every time the default is called.</p>

<pre>  has 'foo' =&gt; ( is =&gt; 'rw', default =&gt; sub { [] } );
</pre>
<p>In fact, using a non-subroutine reference as a default is illegal in Moose.</p>

<pre>  # will fail
  has 'foo' =&gt; ( is =&gt; 'rw', default =&gt; [] );
</pre>
<p>This will blow up, so don't do it.</p>
<p>You'll notice that we use $_[0] in our default sub. When the default subroutine is executed, it is called as a method on the object.</p>
<p>In our case, we're making a new &quot;BinaryTree&quot; object in our default, with the current tree as the parent.</p>
<p>Normally, when an object is instantiated, any defaults are evaluated immediately. With our &quot;BinaryTree&quot; class, this would be a big problem! We'd create the first object, which would immediately try to populate its &quot;left&quot; and &quot;right&quot; attributes, which would create a new &quot;BinaryTree&quot;, which would populate <i>its</i> &quot;left&quot; and &quot;right&quot; slots. Kaboom!</p>
<p>By making our &quot;left&quot; and &quot;right&quot; attributes &quot;lazy&quot;, we avoid this problem. If the attribute has a value when it is read, the default is never executed at all.</p>
<p>We still have one last bit of behavior to add. The autogenerated &quot;right&quot; and &quot;left&quot; accessors are not quite correct. When one of these is set, we want to make sure that we update the parent of the &quot;left&quot; or &quot;right&quot; attribute's tree.</p>
<p>We could write our own accessors, but then why use Moose at all? Instead, we use a &quot;trigger&quot;. A &quot;trigger&quot; accepts a subroutine reference, which will be called as a method whenever the attribute is set. This can happen both during object construction or later by passing a new object to the attribute's accessor method. However, it is not called when a value is provided by a &quot;default&quot; or &quot;builder&quot;.</p>

<pre>  sub _set_parent_for_child {
      my ( $self, $child ) = @_;
      confess &quot;You cannot insert a tree which already has a parent&quot;
          if $child-&gt;has_parent;
      $child-&gt;parent($self);
  }
</pre>
<p>This trigger does two things. First, it ensures that the new child node does not already have a parent. This is done for the sake of simplifying the example. If we wanted to be more clever, we would remove the child from its old parent tree and add it to the new one.</p>
<p>If the child has no parent, we will add it to the current tree, and we ensure that is has the correct value for its &quot;parent&quot; attribute.</p>
<p>As with all the other recipes, <b>BinaryTree</b> can be used just like any other Perl 5 class. A more detailed example of its usage can be found in <i>t/recipes/basics_binarytree_attributefeatures.t</i>.</p> <h2>CONCLUSION</h2>
<p>This recipe introduced several of Moose's advanced features. We hope that this inspires you to think of other ways these features can be used to simplify your code.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>Weak references are tricky things, and should be used sparingly and appropriately (such as in the case of circular refs). If you are not careful, attribute values could disappear &quot;mysteriously&quot; because Perl's reference counting garbage collector has gone and removed the item you are weak-referencing. <p>In short, don't use them unless you know what you are doing :)</p> </dd> 
<dt>(2)</dt> 
<dd>You <i>can</i> use the &quot;default&quot; option without the &quot;lazy&quot; option if you like, as we showed in the second recipe. <p>Also, you can use &quot;builder&quot; instead of &quot;default&quot;. See Moose::Cookbook::Basics::BinaryTree_BuilderAndLazyBuild for details.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
