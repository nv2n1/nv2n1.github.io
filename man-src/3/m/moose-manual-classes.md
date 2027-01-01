---
title: "Moose::Manual::Classes(3)"
name: "moose-manual-classes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-classes/"
description: "Moose::Manual::Classes – Making your classes use Moose (and subclassing)"
---

<p>Moose::Manual::Classes – Making your classes use Moose (and subclassing)</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>USING MOOSE</h2>
<p>Using Moose is very simple, you just &quot;use Moose&quot;:</p>

<pre>  package Person;
  use Moose;
</pre>
<p>That's it, you've made a class with Moose!</p>
<p>There's actually a lot going on here under the hood, so let's step through it.</p>
<p>When you load Moose, a bunch of sugar functions are exported into your class, such as &quot;extends&quot;, &quot;has&quot;, &quot;with&quot;, and more. These functions are what you use to define your class. For example, you might define an attribute ...</p>

<pre>  package Person;
  use Moose;
  has 'ssn' =&gt; ( is =&gt; 'rw' );
</pre>
<p>Attributes are described in the Moose::Manual::Attributes documentation.</p>
<p>Loading Moose also enables the &quot;strict&quot; and &quot;warnings&quot; pragmas in your class.</p>
<p>When you load Moose, your class will become a subclass of Moose::Object. The Moose::Object class provides a default constructor and destructor, as well as object construction helper methods. You can read more about this in the Moose::Manual::Construction document.</p>
<p>As a convenience, Moose creates a new class type for your class. See the Moose::Manual::Types document to learn more about types.</p>
<p>It also creates a Moose::Meta::Class object for your class. This metaclass object is now available by calling a &quot;meta&quot; method on your class, for example &quot;Person-&gt;meta&quot;.</p>
<p>The metaclass object provides an introspection API for your class. It is also used by Moose itself under the hood to add attributes, define parent classes, and so on. In fact, all of Moose's sugar does the real work by calling methods on this metaclass object (and other meta API objects).</p> <h2>SUBCLASSING</h2>
<p>Moose provides a simple sugar function for declaring your parent classes, &quot;extends&quot;:</p>

<pre>  package User;
  use Moose;
  extends 'Person';
  has 'username' =&gt; ( is =&gt; 'rw' );
</pre>
<p>Note that each call to &quot;extends&quot; will <i>reset</i> your parents. For multiple inheritance you must provide all the parents at once, &quot;extends 'Foo', 'Bar'&quot;.</p>
<p>When you call &quot;extends&quot; Moose will try to load any classes you pass.</p>
<p>You can use Moose to extend a non-Moose parent. However, when you do this, you will inherit the parent class's constructor (assuming it is also called &quot;new&quot;). In that case, you will have to take care of initializing attributes manually, either in the parent's constructor, or in your subclass, and you will lose a lot of Moose magic.</p>
<p>See the MooseX::NonMoose module on CPAN if you're interested in extending non-Moose parent classes with Moose child classes.</p> <h2>CLEANING UP MOOSE DROPPINGS</h2>
<p>Moose exports a number of functions into your class. It's a good idea to remove these sugar functions from your class's namespace, so that &quot;Person-&gt;can('has')&quot; will no longer return true.</p>
<p>There are several ways to do this. We recommend using namespace::autoclean, a CPAN module. Not only will it remove Moose exports, it will also remove any other exports.</p>

<pre>  package Person;
  use namespace::autoclean;
  use Moose;
</pre>
<p>If you absolutely can't use a CPAN module (but can use Moose?), you can write &quot;no Moose&quot; at the end of your class. This will remove any Moose exports in your class.</p>

<pre>  package Person;
  use Moose;
  has 'ssn' =&gt; ( is =&gt; 'rw' );
  no Moose;
</pre> <h2>MAKING IT FASTER</h2>
<p>Moose has a feature called &quot;immutabilization&quot; that you can use to greatly speed up your classes at runtime. However, using it incurs a cost when your class is first being loaded. When you make your class immutable you tell Moose that you will not be changing it in the future. You will not be adding any more attributes, methods, roles, etc.</p>
<p>This allows Moose to generate code specific to your class. In particular, it creates an &quot;inline&quot; constructor, making object construction much faster.</p>
<p>To make your class immutable you simply call &quot;make_immutable&quot; on your class's metaclass object.</p>

<pre>  __PACKAGE__-&gt;meta-&gt;make_immutable;
</pre> <h3>Immutabilization and new()</h3>
<p>If you override new() in your class, then the immutabilization code will not be able to provide an optimized constructor for your class. Instead, you should use a BUILD() method, which will be called from the inlined constructor.</p>
<p>Alternately, if you really need to provide a different new(), you can also provide your own immutabilization method. Doing so requires extending the Moose metaclasses, and is well beyond the scope of this manual.</p> <h2>INSTANTIATING CLASSES</h2>
<p>When you're ready to use Moose classes in an application, reference them in your code in the regular Perl OO way by including a &quot;use&quot; directive at the top of the file where the objects should be created.</p>

<pre>  use Person;
  my $person = Person-&gt;new(
    # attribute values at instantiation
    # go here
    ssn =&gt; '123456789',
  );
</pre> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
