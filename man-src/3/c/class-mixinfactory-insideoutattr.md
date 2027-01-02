---
title: "Class::MixinFactory::InsideOutAttr(3)"
name: "class-mixinfactory-insideoutattr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory-insideoutattr/"
description: "Class::MixinFactory::InsideOutAttr – Method maker for inside out data"
---

<p>Class::MixinFactory::InsideOutAttr – Method maker for inside out data</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class;
  use Class::MixinFactory::InsideOutAttr qw( foo bar baz );
  sub new { ... } 
  package main;
  My::Class-&gt;foo( 'Foozle' );
  print My::Class-&gt;foo();
  my $object = My::Class-&gt;new();
  $object-&gt;foo( 'Bolix' );
  print $object-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>A simple method maker with opaque data storage.</p> <h3>Usage</h3>
<p>To generate accessor methods for your class, use this package and pass the desired method names to the use or import statement.</p>
<p>Generates get/set accessor methods which can store values for a class or its instances. Each method stores the values associated with various objects in an hash keyed by the object's stringified identity.</p> <h3>Destruction</h3>
<p>A DESTROY method is installed to remove data for expired objects from the storage hash. (If the DESTROY method is not called, your program will not release this data and memory will be wasted.)</p>
<p>If you implement your own DESTROY method, it should also call &quot;Class::MixinFactory::InsideOutAttr::destroy($self)&quot;.</p> <h2>SEE ALSO</h2>
<p>This class is used internally by Class::MixinFactory.</p>
<p>This is similar to the functionality provided by Class::MakeMethods::Template::InsideOut; for a more generalized approach to this issue see Class::MakeMethods.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MixinFactory::ReadMe.</p>
