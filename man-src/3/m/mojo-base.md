---
title: "Mojo::Base(3)"
name: "mojo-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-base/"
description: "Mojo::Base – Minimal base class for Mojo projects"
---

<p>Mojo::Base – Minimal base class for Mojo projects</p> <h2>SYNOPSIS</h2>
<pre><code>  package Cat;
  use Mojo::Base -base;
  has name =&gt; 'Nyan';
  has ['age', 'weight'] =&gt; 4;
  package Tiger;
  use Mojo::Base 'Cat';
  has friend  =&gt; sub { Cat-&gt;new };
  has stripes =&gt; 42;
  package main;
  use Mojo::Base -strict;
  my $mew = Cat-&gt;new(name =&gt; 'Longcat');
  say $mew-&gt;age;
  say $mew-&gt;age(3)-&gt;weight(5)-&gt;age;
  my $rawr = Tiger-&gt;new(stripes =&gt; 38, weight =&gt; 250);
  say $rawr-&gt;tap(sub { $_-&gt;friend-&gt;name('Tacgnol') })-&gt;weight;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Base is a simple base class for Mojo projects with fluent interfaces.</p>

<pre>  # Automatically enables &quot;strict&quot;, &quot;warnings&quot;, &quot;utf8&quot; and Perl 5.16 features
  use Mojo::Base -strict;
  use Mojo::Base -base;
  use Mojo::Base 'SomeBaseClass';
  use Mojo::Base -role;
</pre>
<p>All four forms save a lot of typing. Note that role support depends on Role::Tiny (2.000001+).</p>

<pre>  # use Mojo::Base -strict;
  use strict;
  use warnings;
  use utf8;
  use feature ':5.16';
  use mro;
  # use Mojo::Base -base;
  use strict;
  use warnings;
  use utf8;
  use feature ':5.16';
  use mro;
  push @ISA, 'Mojo::Base';
  sub has { Mojo::Base::attr(__PACKAGE__, @_) }
  # use Mojo::Base 'SomeBaseClass';
  use strict;
  use warnings;
  use utf8;
  use feature ':5.16';
  use mro;
  require SomeBaseClass;
  push @ISA, 'SomeBaseClass';
  sub has { Mojo::Base::attr(__PACKAGE__, @_) }
  # use Mojo::Base -role;
  use strict;
  use warnings;
  use utf8;
  use feature ':5.16';
  use mro;
  use Role::Tiny;
  sub has { Mojo::Base::attr(__PACKAGE__, @_) }
</pre>
<p>On Perl 5.20+ you can also use the &quot;-signatures&quot; flag with all four forms and enable support for subroutine signatures.</p>

<pre>  # Also enable signatures
  use Mojo::Base -strict, -signatures;
  use Mojo::Base -base, -signatures;
  use Mojo::Base 'SomeBaseClass', -signatures;
  use Mojo::Base -role, -signatures;
</pre>
<p>If you have Future::AsyncAwait 0.52+ installed you can also use the &quot;-async_await&quot; flag to activate the &quot;async&quot; and &quot;await&quot; keywords to deal much more efficiently with promises.</p>

<pre>  # Also enable async/await
  use Mojo::Base -strict, -async_await;
  use Mojo::Base -base, -signatures, -async_await;
</pre>
<p>This will also disable experimental warnings on versions of Perl where this feature was still experimental.</p> <h2>FLUENT INTERFACES</h2>
<p>Fluent interfaces are a way to design object-oriented APIs around method chaining to create domain-specific languages, with the goal of making the readability of the source code close to written prose.</p>

<pre>  package Duck;
  use Mojo::Base -base, -signatures;
  has 'name';
  sub quack ($self) {
    my $name = $self-&gt;name;
    say &quot;$name: Quack!&quot;
  }
</pre>
<p>Mojo::Base will help you with this by having all attribute accessors created with &quot;has&quot; (or &quot;attr&quot;) return their invocant ($self) whenever they are used to assign a new attribute value.</p>

<pre>  Duck-&gt;new-&gt;name('Donald')-&gt;quack;
</pre>
<p>In this case the &quot;name&quot; attribute accessor is called on the object created by &quot;Duck-&gt;new&quot;. It assigns a new attribute value and then returns the &quot;Duck&quot; object, so the &quot;quack&quot; method can be called on it afterwards. These method chains can continue until one of the methods called does not return the &quot;Duck&quot; object.</p> <h2>FUNCTIONS</h2>
<p>Mojo::Base implements the following functions, which can be imported with the &quot;-base&quot; flag or by setting a base class.</p> <h3>has</h3>
<pre>  has 'name';
  has ['name1', 'name2', 'name3'];
  has name =&gt; 'foo';
  has name =&gt; sub {...};
  has ['name1', 'name2', 'name3'] =&gt; 'foo';
  has ['name1', 'name2', 'name3'] =&gt; sub {...};
  has name =&gt; sub {...}, weak =&gt; 1;
  has name =&gt; undef, weak =&gt; 1;
  has ['name1', 'name2', 'name3'] =&gt; sub {...}, weak =&gt; 1;
</pre>
<p>Create attributes for hash-based objects, just like the &quot;attr&quot; method.</p> <h2>METHODS</h2>
<p>Mojo::Base implements the following methods.</p> <h3>attr</h3>
<pre>  $object-&gt;attr('name');
  SubClass-&gt;attr('name');
  SubClass-&gt;attr(['name1', 'name2', 'name3']);
  SubClass-&gt;attr(name =&gt; 'foo');
  SubClass-&gt;attr(name =&gt; sub {...});
  SubClass-&gt;attr(['name1', 'name2', 'name3'] =&gt; 'foo');
  SubClass-&gt;attr(['name1', 'name2', 'name3'] =&gt; sub {...});
  SubClass-&gt;attr(name =&gt; sub {...}, weak =&gt; 1);
  SubClass-&gt;attr(name =&gt; undef, weak =&gt; 1);
  SubClass-&gt;attr(['name1', 'name2', 'name3'] =&gt; sub {...}, weak =&gt; 1);
</pre>
<p>Create attribute accessors for hash-based objects, an array reference can be used to create more than one at a time. Pass an optional second argument to set a default value, it should be a constant or a callback. The callback will be executed at accessor read time if there's no set value, and gets passed the current instance of the object as first argument. Accessors can be chained, that means they return their invocant when they are called with an argument.</p>
<p>These options are currently available:</p>
<dl> 
<dt>weak</dt> 
<dd> <pre>  weak =&gt; $bool
    </pre> <p>Weaken attribute reference to avoid circular references and memory leaks.</p> </dd>
</dl> <h3>new</h3>
<pre>  my $object = SubClass-&gt;new;
  my $object = SubClass-&gt;new(name =&gt; 'value');
  my $object = SubClass-&gt;new({name =&gt; 'value'});
</pre>
<p>This base class provides a basic constructor for hash-based objects. You can pass it either a hash or a hash reference with attribute values.</p> <h3>tap</h3>
<pre>  $object = $object-&gt;tap(sub {...});
  $object = $object-&gt;tap('some_method');
  $object = $object-&gt;tap('some_method', @args);
</pre>
<p>Tap into a method chain to perform operations on an object within the chain (also known as a K combinator or Kestrel). The object will be the first argument passed to the callback, and is also available as $_. The callback's return value will be ignored; instead, the object (the callback's first argument) will be the return value. In this way, arbitrary code can be used within (i.e., spliced or tapped into) a chained set of object method calls.</p>

<pre>  # Longer version
  $object = $object-&gt;tap(sub { $_-&gt;some_method(@args) });
  # Inject side effects into a method chain
  $object-&gt;foo('A')-&gt;tap(sub { say $_-&gt;foo })-&gt;foo('B');
</pre> <h3>with_roles</h3>
<pre>  my $new_class = SubClass-&gt;with_roles('SubClass::Role::One');
  my $new_class = SubClass-&gt;with_roles('+One', '+Two');
  $object       = $object-&gt;with_roles('+One', '+Two');
</pre>
<p>Create a new class with one or more Role::Tiny roles. If called on a class returns the new class, or if called on an object reblesses the object into the new class. For roles following the naming scheme &quot;MyClass::Role::RoleName&quot; you can use the shorthand &quot;+RoleName&quot;. Note that role support depends on Role::Tiny (2.000001+).</p>

<pre>  # Create a new class with the role &quot;SubClass::Role::Foo&quot; and instantiate it
  my $new_class = SubClass-&gt;with_roles('+Foo');
  my $object    = $new_class-&gt;new;
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
