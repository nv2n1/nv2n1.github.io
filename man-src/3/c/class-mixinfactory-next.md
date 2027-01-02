---
title: "Class::MixinFactory::NEXT(3)"
name: "class-mixinfactory-next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory-next/"
description: "Class::MixinFactory::NEXT – Superclass method redispatch for mixins"
---

<p>Class::MixinFactory::NEXT – Superclass method redispatch for mixins</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MixinFactory::NEXT;
  package My::BaseClass;  
  sub foo { return "Foo Bar" }
  package My::Logging;
  sub foo { warn "Calling foo"; (shift)-&gt;NEXT('foo', @_) }
  package My::MixedClass;
  @ISA = ( 'My::Logging', 'My::BaseClass', 'Class::MixinFactory::NEXT'; );
  package main;
  print My::MixedClass-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>Enhanced superclass method dispatch for use inside mixin class methods. Allows mixin classes to redispatch to other classes in the inheritance tree without themselves inheriting from anything.</p> <h3>Public Methods</h3>
<p>This package defines one method, named NEXT.</p>

<pre>  $callee-&gt;NEXT( $method, @args );
</pre>
<p>Searches the inheritance tree of the callee until it finds the package from which NEXT is being called, and then continues searching until the next class which can perform the named method.</p>
<p>Unlike SUPER, this method will backtrack down the inheritance tree to find implementations later in the search path even if they are on a separate branch.</p> <h2>SEE ALSO</h2>
<p>This class is automatically included by Class::MixinFactory.</p>
<p>This is similar to the functionality provided by NEXT::ACTUAL, but without using AUTOLOAD; for a more generalized approach to this issue see NEXT.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MixinFactory::ReadMe.</p>
