---
title: "Moose::Cookbook::Basics::Point_AttributesAndSubclassing(3)"
name: "moose-cookbook-basics-point_attributesandsubclassing"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-point_attributesandsubclassing/"
description: "Moose::Cookbook::Basics::Point_AttributesAndSubclassing – Point and Point3D classes, showing basic attributes and subclassing."
---

<p>Moose::Cookbook::Basics::Point_AttributesAndSubclassing – Point and Point3D classes, showing basic attributes and subclassing.</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Point;
  use Moose;
  has 'x' =&gt; (isa =&gt; 'Int', is =&gt; 'rw', required =&gt; 1);
  has 'y' =&gt; (isa =&gt; 'Int', is =&gt; 'rw', required =&gt; 1);
  sub clear {
      my $self = shift;
      $self-&gt;x(0);
      $self-&gt;y(0);
  }
  package Point3D;
  use Moose;
  extends 'Point';
  has 'z' =&gt; (isa =&gt; 'Int', is =&gt; 'rw', required =&gt; 1);
  after 'clear' =&gt; sub {
      my $self = shift;
      $self-&gt;z(0);
  };
  package main;
  # hash or hashrefs are ok for the constructor
  my $point1 = Point-&gt;new(x =&gt; 5, y =&gt; 7);
  my $point2 = Point-&gt;new({x =&gt; 5, y =&gt; 7});
  my $point3d = Point3D-&gt;new(x =&gt; 5, y =&gt; 42, z =&gt; -5);</code></pre><h2>DESCRIPTION</h2>
<p>This is the classic Point example. It is taken directly from the Perl 6 Apocalypse 12 document, and is similar to the example found in the classic K&amp;R C book as well.</p>
<p>As with all Perl 5 classes, a Moose class is defined in a package. Moose handles turning on &quot;strict&quot; and &quot;warnings&quot; for us, so all we need to do is say &quot;use Moose&quot;, and no kittens will die.</p>
<p>When Moose is loaded, it exports a set of sugar functions into our package. This means that we import some functions which serve as Moose &quot;keywords&quot;. These aren't real language keywords, they're just Perl functions exported into our package.</p>
<p>Moose automatically makes our package a subclass of Moose::Object. The Moose::Object class provides us with a constructor that respects our attributes, as well other features. See Moose::Object for details.</p>
<p>Now, onto the keywords. The first one we see here is &quot;has&quot;, which defines an instance attribute in our class:</p>

<pre>  has 'x' =&gt; (isa =&gt; 'Int', is =&gt; 'rw', required =&gt; 1);
</pre>
<p>This will create an attribute named &quot;x&quot;. The &quot;isa&quot; parameter says that we expect the value stored in this attribute to pass the type constraint for &quot;Int&quot; (1). The accessor generated for this attribute will be read-write.</p>
<p>The &quot;required =&gt; 1&quot; parameter means that this attribute must be provided when a new object is created. A point object without coordinates doesn't make much sense, so we don't allow it.</p>
<p>We have defined our attributes; next we define our methods. In Moose, as with regular Perl 5 OO, a method is just a subroutine defined within the package:</p>

<pre>  sub clear {
      my $self = shift;
      $self-&gt;x(0);
      $self-&gt;y(0);
  }
</pre>
<p>That concludes the <b>Point</b> class.</p>
<p>Next we have a subclass of <b>Point</b>, <b>Point3D</b>. To declare our superclass, we use the Moose keyword &quot;extends&quot;:</p>

<pre>  extends 'Point';
</pre>
<p>The &quot;extends&quot; keyword works much like &quot;use base&quot;/&quot;use parent&quot;. First, it will attempt to load your class if needed. However, unlike &quot;base&quot;, the &quot;extends&quot; keyword will <i>overwrite</i> any previous values in your package's @ISA, where &quot;use base&quot; will &quot;push&quot; values onto the package's @ISA.</p>
<p>It is my opinion that the behavior of &quot;extends&quot; is more intuitive. (2).</p>
<p>Next we create a new attribute for <b>Point3D</b> called &quot;z&quot;.</p>

<pre>  has 'z' =&gt; (isa =&gt; 'Int', is =&gt; 'rw', required =&gt; 1);
</pre>
<p>This attribute is just like <b>Point</b>'s &quot;x&quot; and &quot;y&quot; attributes.</p>
<p>The &quot;after&quot; keyword demonstrates a Moose feature called &quot;method modifiers&quot; (or &quot;advice&quot; for the AOP inclined):</p>

<pre>  after 'clear' =&gt; sub {
      my $self = shift;
      $self-&gt;z(0);
  };
</pre>
<p>When &quot;clear&quot; is called on a <b>Point3D</b> object, our modifier method gets called as well. Unsurprisingly, the modifier is called <i>after</i> the real method.</p>
<p>In this case, the real &quot;clear&quot; method is inherited from <b>Point</b>. Our modifier method receives the same arguments as those passed to the modified method (just $self here).</p>
<p>Of course, using the &quot;after&quot; modifier is not the only way to accomplish this. This <b>is</b> Perl, right? You can get the same results with this code:</p>

<pre>  sub clear {
      my $self = shift;
      $self-&gt;SUPER::clear();
      $self-&gt;z(0);
  }
</pre>
<p>You could also use another Moose method modifier, &quot;override&quot;:</p>

<pre>  override 'clear' =&gt; sub {
      my $self = shift;
      super();
      $self-&gt;z(0);
  };
</pre>
<p>The &quot;override&quot; modifier allows you to use the &quot;super&quot; keyword to dispatch to the superclass's method in a very Ruby-ish style.</p>
<p>The choice of whether to use a method modifier, and which one to use, is often a question of style as much as functionality.</p>
<p>Since <b>Point</b> inherits from Moose::Object, it will also inherit the default Moose::Object constructor:</p>

<pre>  my $point1 = Point-&gt;new(x =&gt; 5, y =&gt; 7);
  my $point2 = Point-&gt;new({x =&gt; 5, y =&gt; 7});
  my $point3d = Point3D-&gt;new(x =&gt; 5, y =&gt; 42, z =&gt; -5);
</pre>
<p>The &quot;new&quot; constructor accepts a named argument pair for each attribute defined by the class, which you can provide as a hash or hash reference. In this particular example, the attributes are required, and calling &quot;new&quot; without them will throw an error.</p>

<pre>  my $point = Point-&gt;new( x =&gt; 5 ); # no y, kaboom!
</pre>
<p>From here on, we can use $point and $point3d just as you would any other Perl 5 object. For a more detailed example of what can be done, you can refer to the <i>t/recipes/basics_point_attributesandsubclassing.t</i> test file.</p> <h3>Moose Objects are Just Hashrefs</h3>
<p>While this all may appear rather magical, it's important to realize that Moose objects are just hash references under the hood (3). For example, you could pass $self to &quot;Data::Dumper&quot; and you'd get exactly what you'd expect.</p>
<p>You could even poke around inside the object's data structure, but that is strongly discouraged.</p>
<p>The fact that Moose objects are hashrefs means it is easy to use Moose to extend non-Moose classes, as long as they too are hash references. If you want to extend a non-hashref class, check out &quot;MooseX::InsideOut&quot;.</p> <h2>CONCLUSION</h2>
<p>This recipe demonstrates some basic Moose concepts, attributes, subclassing, and a simple method modifier.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>Moose provides a number of builtin type constraints, of which &quot;Int&quot; is one. For more information on the type constraint system, see Moose::Util::TypeConstraints.</dd> 
<dt>(2)</dt> 
<dd>The &quot;extends&quot; keyword supports multiple inheritance. Simply pass all of your superclasses to &quot;extends&quot; as a list:  <pre>  extends 'Foo', 'Bar', 'Baz';
    </pre> </dd> 
<dt>(3)</dt> 
<dd>Moose supports using instance structures other than blessed hash references (such as glob references - see MooseX::GlobRef).</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Method Modifiers</dt> 
<dd>The concept of method modifiers is directly ripped off from CLOS. A great explanation of them can be found by following this link. <p>&lt;http://www.gigamonkeys.com/book/object-reorientation-generic-functions.html&gt;</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
