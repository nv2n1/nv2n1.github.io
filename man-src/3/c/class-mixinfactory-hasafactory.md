---
title: "Class::MixinFactory::HasAFactory(3)"
name: "class-mixinfactory-hasafactory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory-hasafactory/"
description: "Class::MixinFactory::HasAFactory – Delegates to a Factory"
---

<p>Class::MixinFactory::HasAFactory – Delegates to a Factory</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::BaseClass;
  @ISA = 'Class::MixinFactory::HasAFactory';
  sub new { ... }
  sub foo { return "Foo Bar" }
  package My::Logging;
  sub foo { warn "Calling foo"; (shift)-&gt;NEXT('foo', @_) }
  package My::UpperCase;
  sub foo { uc( (shift)-&gt;NEXT('foo', @_) ) }
  package main;
  use My::BaseClass;
  print My::BaseClass-&gt;class()-&gt;new()-&gt;foo();
  print My::BaseClass-&gt;class( 'Logging' )-&gt;new()-&gt;foo();
  print My::BaseClass-&gt;class( 'UpperCase' )-&gt;new()-&gt;foo();
  print My::BaseClass-&gt;class( 'Logging', 'UpperCase' )-&gt;new()-&gt;foo();</code></pre><h2>DESCRIPTION</h2>
<p>A class for use by classes which want a factory method.</p>
<p>Inherit from this class to obtain the <b>class()</b> factory method, described below.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>mixin_factory()</b></dt> 
<dd> <pre>  BaseClass-&gt;mixin_factory() : $factory_object
    </pre> <p>Gets the associated mixin factory. Generated the first time it is needed.</p> </dd> 
<dt><b>class()</b></dt> 
<dd> <pre>  BaseClass-&gt;class( @mixins ) : $package_name
    </pre> <p>Calls the <b>class()</b> method on the associated mixin factory.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For a facade interface that facilitates access to this functionality, see Class::MixinFactory.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MixinFactory::ReadMe.</p>
