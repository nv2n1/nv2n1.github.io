---
title: "Class::MixinFactory::Factory(3)"
name: "class-mixinfactory-factory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mixinfactory-factory/"
description: "Class::MixinFactory::Factory – Class Factory with Selection of Mixins"
---

<p>Class::MixinFactory::Factory – Class Factory with Selection of Mixins</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MixinFactory::Factory;
  my $factory = Class::MixinFactory::Factory-&gt;new();
  
  $factory-&gt;base_class( "MyClass");
  $factory-&gt;mixin_prefix( "MyMixins" );
  $factory-&gt;mixed_prefix( "MyClasses" );
  my $class = $factory-&gt;class( @mixins );</code></pre><h2>DESCRIPTION</h2>
<p>A mixin factory generates new classes at run-time which inherit from each of several classes.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd> <pre>  $factory_class-&gt;new() : $factory
  $factory_class-&gt;new( %attributes ) : $factory
    </pre> <p>Create a new factory object.</p> <p>May be passed a hash of attributes, with the key matching one of the supported accessor methods named below and the value containing the value to assign.</p> </dd> 
<dt><b>base_class()</b></dt> 
<dd> <pre>  $factory-&gt;base_class() : $package_name
  $factory-&gt;base_class( $package_name )
    </pre> <p>Required. Get or set the base class to be inherited from by all mixed classes.</p> </dd> 
<dt><b>mixin_prefix()</b></dt> 
<dd> <pre>  $factory-&gt;mixin_prefix() : $package_name
  $factory-&gt;mixin_prefix( $package_name )
    </pre> <p>Optional. Get or set a prefix to be placed before all mixin class names that don't contain a double-colon. Defaults to the name of the base class.</p> </dd> 
<dt><b>mixed_prefix()</b></dt> 
<dd> <pre>  $factory-&gt;mixed_prefix() : $package_name
  $factory-&gt;mixed_prefix( $package_name )
    </pre> <p>Optional. Get or set a prefix to be placed before all generated class names. Defaults to the name of the base class or the factory class followed by &quot;::AUTO&quot;</p> </dd> 
<dt><b>class()</b></dt> 
<dd> <pre>  $factory-&gt;class( @mixins ) : $package_name
    </pre> <p>Find or generate a class combining the requested mixin classes.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>For a facade interface that facilitates access to this functionality, see Class::MixinFactory.</p>
<p>For distribution, installation, support, copyright and license information, see Class::MixinFactory::ReadMe.</p>
