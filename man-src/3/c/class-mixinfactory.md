---
title: "Class::MixinFactory(3)"
name: "class-mixinfactory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory/"
description: "Class::MixinFactory – Class Factory with Selection of Mixins"
---

<p>Class::MixinFactory – Class Factory with Selection of Mixins</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MixinFactory -hasafactory;
  sub new { ... }
  sub foo { return "Foo Bar" }
  package MyClass::Logging;
  sub foo { warn "Calling foo"; (shift)-&gt;NEXT('foo', @_) }
  package MyClass::UpperCase;
  sub foo { uc( (shift)-&gt;NEXT('foo', @_) ) }
  package main;
  my $class = MyClass-&gt;class( 'Logging', 'UpperCase' );
  print $class-&gt;new()-&gt;foo(); 
  # Calls MyClass::Logging::foo, MyClass::UpperCase::foo, MyClass::foo</code></pre><h2>DESCRIPTION</h2>
<p>This distribution facilitates the run-time generation of classes which inherit from a base class and some optional selection of mixin classes.</p>
<p>A factory is provided to generate the mixed classes with multiple inheritance. A NEXT method allows method redispatch up the inheritance chain.</p> <h2>USAGE</h2>
<p>The Class::MixinFactory package is just a facade that loads the necessary classes and provides a few import options for compile-time convenience.</p> <h3>Factory Interface</h3>
<p>To generate an object with some combination of mixins, you first pass the names of the mixin classes to a class factory which will generate a mixed class. (Or return the name of the already generated class, if there has been a previous request with the same combination of mixins.)</p>
<p>You can add a factory method to your base class, create a separate factory object, or inherit to produce a factory class.</p>
<dl> 
<dt>Factory Method</dt> 
<dd>To add a factory method to a base class, inherit from the Class::MixinFactory::HasAFactory class, or use the &quot;-hasafactory&quot; import option:  <pre>  package MyClass;
  use Class::MixinFactory -hasafactory;
  package main;
  my $class = MyClass-&gt;class( 'Logging', 'UpperCase' );
  print $class-&gt;new()-&gt;foo();
    </pre> </dd> 
<dt>Factory Class</dt> 
<dd>To create a new class which will act as a factory for another base class, inherit from the Class::MixinFactory::Factory class, or use the &quot;-isafactory&quot; import option:  <pre>  package MyClass::Factory;
  use Class::MixinFactory -isafactory;
  MyClass::Factory-&gt;base_class( &quot;MyClass&quot; );
  package main;
  my $class = MyClass::Factory-&gt;class( 'Logging', 'UpperCase' );
  print $class-&gt;new()-&gt;foo();
    </pre> </dd> 
<dt>Factory Object</dt> 
<dd>To create an object which will act as a factory, create a Class::MixinFactory::Factory instance by calling the <b>new()</b> method:  <pre>  use Class::MixinFactory;
  my $factory = Class::MixinFactory-&gt;new();
  $factory-&gt;base_class( &quot;MyClass&quot; );
  my $class = $factory-&gt;class( 'Logging', 'UpperCase' );
  print $class-&gt;new()-&gt;foo();
    </pre> </dd>
</dl> <h3>Inheriting from a Mixed Class</h3>
<dl> 
<dt>Inheriting with a Factory Method or Factory Object</dt> 
<dd>A subclass can inherit from a mixed class:  <pre>  package MyClass::CustomWidget;
  @ISA = MyClass-&gt;class( 'Logging', 'UpperCase' );
  sub foo { local $_ = (shift)-&gt;NEXT('foo', @_); tr[a-z][z-a]; $_ }
  package main;
  print MyClass::CustomWidget-&gt;new()-&gt;foo();
    </pre> </dd> 
<dt>Inheriting with a Factory Class</dt> 
<dd>A subclass can use a factory class to define its own inheritance:  <pre>  package MyClass::CustomWidget;
  use Class::MixinFactory -isasubclass,
        MyClass::Factory =&gt; 'Logging', 'UpperCase';
  sub foo { local $_ = (shift)-&gt;NEXT('foo', @_); tr[a-z][z-a]; $_ }
  package main;
  print MyClass::CustomWidget-&gt;new()-&gt;foo();
    </pre> </dd>
</dl> <h3>Configuring a Factory</h3>
<p>Factories support methods that control which classes they will use.</p>
<p>The base class will be inherited from by all mixed classes.</p>

<pre>  $factory-&gt;base_class( &quot;HelloWorld&quot; );
</pre>
<p>The mixin prefix is prepended to the mixin names passed to the <b>class()</b> method. Mixin names that contain a &quot;::&quot; are assumed to be fully qualified and are not changed. If empty, the base_class is used.</p>

<pre>  $factory-&gt;mixin_prefix( 'HelloFeature' );
</pre>
<p>The mixed prefix is at the start of all generated class names. If empty, the base_class is used, or the factory's class name.</p>

<pre>  $factory-&gt;mixed_prefix( 'HelloClass' );
</pre> <h3>Writing a Mixin Class</h3>
<p>Writing a mixin class is almost the same as writing a subclass, except where methods need to redispatch to the base-class implementation. (The SUPER::method syntax will only search for classes that the mixin itself inherits from; to search back up the inheritance tree and explore other branches, another redispatch mechanism is needed.)</p>
<p>A method named NEXT is provided to continue the search through to the next class which provides a given method. The order in which mixins are stacked is significant, so the caller should understand how their behaviors interact. (See Class::MixinFactory::NEXT.)</p> <h2>SEE ALSO</h2>
<p>For distribution, installation, support, copyright and license information, see Class::MixinFactory::ReadMe.</p>
