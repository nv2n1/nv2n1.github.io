---
title: "Class::Tiny(3)"
name: "class-tiny"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-tiny/"
description: "Class::Tiny – Minimalist class construction"
---

<p>Class::Tiny – Minimalist class construction</p> <h2>VERSION</h2>
<p>version 1.008</p> <h2>SYNOPSIS</h2>
<p>In Person.pm:</p><pre><code>  package Person;
  use Class::Tiny qw( name );
  1;</code></pre><p>In Employee.pm:</p><pre><code>  package Employee;
  use parent 'Person';
  use Class::Tiny qw( ssn ), {
    timestamp =&gt; sub { time }   # attribute with default
  };
  1;</code></pre><p>In example.pl:</p><pre><code>  use Employee;
  my $obj = Employee-&gt;new( name =&gt; "Larry", ssn =&gt; "111-22-3333" );
  # unknown attributes are ignored
  my $obj = Employee-&gt;new( name =&gt; "Larry", OS =&gt; "Linux" );
  # $obj-&gt;{OS} does not exist</code></pre><h2>DESCRIPTION</h2>
<p>This module offers a minimalist class construction kit in around 120 lines of code. Here is a list of features:</p>
<ul> <li>defines attributes via import arguments</li> <li>generates read-write accessors</li> <li>supports lazy attribute defaults</li> <li>supports custom accessors</li> <li>superclass provides a standard &quot;new&quot; constructor</li> <li>&quot;new&quot; takes a hash reference or list of key/value pairs</li> <li>&quot;new&quot; supports providing &quot;BUILDARGS&quot; to customize constructor options</li> <li>&quot;new&quot; calls &quot;BUILD&quot; for each class from parent to child</li> <li>superclass provides a &quot;DESTROY&quot; method</li> <li>&quot;DESTROY&quot; calls &quot;DEMOLISH&quot; for each class from child to parent</li>
</ul>
<p>Multiple-inheritance is possible, with superclass order determined via mro::get_linear_isa.</p>
<p>It uses no non-core modules for any recent Perl. On Perls older than v5.10 it requires MRO::Compat. On Perls older than v5.14, it requires Devel::GlobalDestruction.</p> <h2>USAGE</h2> <h3>Defining attributes</h3>
<p>Define attributes as a list of import arguments:</p>

<pre>    package Foo::Bar;
    use Class::Tiny qw(
        name
        id
        height
        weight
    );
</pre>
<p>For each attribute, a read-write accessor is created unless a subroutine of that name already exists:</p>

<pre>    $obj-&gt;name;               # getter
    $obj-&gt;name( &quot;John Doe&quot; ); # setter
</pre>
<p>Attribute names must be valid subroutine identifiers or an exception will be thrown.</p>
<p>You can specify lazy defaults by defining attributes with a hash reference. Keys define attribute names and values are constants or code references that will be evaluated when the attribute is first accessed if no value has been set. The object is passed as an argument to a code reference.</p>

<pre>    package Foo::WithDefaults;
    use Class::Tiny qw/name id/, {
        title     =&gt; 'Peon',
        skills    =&gt; sub { [] },
        hire_date =&gt; sub { $_[0]-&gt;_build_hire_date },
    };
</pre>
<p>When subclassing, if multiple accessors of the same name exist in different classes, any default (or lack of default) is determined by standard method resolution order.</p>
<p>To make your own custom accessors, just pre-declare the method name before loading Class::Tiny:</p>

<pre>    package Foo::Bar;
    use subs 'id';
    use Class::Tiny qw( name id );
    sub id { ... }
</pre>
<p>Even if you pre-declare a method name, you must include it in the attribute list for Class::Tiny to register it as a valid attribute.</p>
<p>If you set a default for a custom accessor, your accessor will need to retrieve the default and do something with it:</p>

<pre>    package Foo::Bar;
    use subs 'id';
    use Class::Tiny qw( name ), { id =&gt; sub { int(rand(2*31)) } };
    sub id {
        my $self = shift;
        if (@_) {
            return $self-&gt;{id} = shift;
        }
        elsif ( exists $self-&gt;{id} ) {
            return $self-&gt;{id};
        }
        else {
            my $defaults =
                Class::Tiny-&gt;get_all_attribute_defaults_for( ref $self );
            return $self-&gt;{id} = $defaults-&gt;{id}-&gt;();
        }
    }
</pre> <h3>Class::Tiny::Object is your base class</h3>
<p>If your class <b>does not</b> already inherit from some class, then Class::Tiny::Object will be added to your @ISA to provide &quot;new&quot; and &quot;DESTROY&quot;.</p>
<p>If your class <b>does</b> inherit from something, then no additional inheritance is set up. If the parent subclasses Class::Tiny::Object, then all is well. If not, then you'll get accessors set up but no constructor or destructor. Don't do that unless you really have a special need for it.</p>
<p>Define subclasses as normal. It's best to define them with base, parent or superclass before defining attributes with Class::Tiny so the @ISA array is already populated at compile-time:</p>

<pre>    package Foo::Bar::More;
    use parent 'Foo::Bar';
    use Class::Tiny qw( shoe_size );
</pre> <h3>Object construction</h3>
<p>If your class inherits from Class::Tiny::Object (as it should if you followed the advice above), it provides the &quot;new&quot; constructor for you.</p>
<p>Objects can be created with attributes given as a hash reference or as a list of key/value pairs:</p>

<pre>    $obj = Foo::Bar-&gt;new( name =&gt; &quot;David&quot; );
    $obj = Foo::Bar-&gt;new( { name =&gt; &quot;David&quot; } );
</pre>
<p>If a reference is passed as a single argument, it must be able to be dereferenced as a hash or an exception is thrown.</p>
<p>Unknown attributes in the constructor arguments will be ignored. Prior to version 1.000, unknown attributes were an error, but this made it harder for people to cleanly subclass Class::Tiny classes so this feature was removed.</p>
<p>You can define a &quot;BUILDARGS&quot; method to change how arguments to new are handled. It will receive the constructor arguments as they were provided and must return a hash reference of key/value pairs (or else throw an exception).</p>

<pre>    sub BUILDARGS {
       my $class = shift;
       my $name = shift || &quot;John Doe&quot;;
       return { name =&gt; $name };
     };
     Foo::Bar-&gt;new( &quot;David&quot; );
     Foo::Bar-&gt;new(); # &quot;John Doe&quot;
</pre>
<p>Unknown attributes returned from &quot;BUILDARGS&quot; will be ignored.</p> <h3>BUILD</h3>
<p>If your class or any superclass defines a &quot;BUILD&quot; method, it will be called by the constructor from the furthest parent class down to the child class after the object has been created.</p>
<p>It is passed the constructor arguments as a hash reference. The return value is ignored. Use &quot;BUILD&quot; for validation, checking required attributes or setting default values that depend on other attributes.</p>

<pre>    sub BUILD {
        my ($self, $args) = @_;
        for my $req ( qw/name age/ ) {
            croak &quot;$req attribute required&quot; unless defined $self-&gt;$req;
        }
        croak &quot;Age must be non-negative&quot; if $self-&gt;age &lt; 0;
        $self-&gt;msg( &quot;Hello &quot; . $self-&gt;name );
    }
</pre>
<p>The argument reference is a copy, so deleting elements won't affect data in the original (but changes will be passed to other BUILD methods in @ISA).</p> <h3>DEMOLISH</h3>
<p>Class::Tiny provides a &quot;DESTROY&quot; method. If your class or any superclass defines a &quot;DEMOLISH&quot; method, they will be called from the child class to the furthest parent class during object destruction. It is provided a single boolean argument indicating whether Perl is in global destruction. Return values are ignored. Errors are caught and rethrown.</p>

<pre>    sub DEMOLISH {
        my ($self, $global_destruct) = @_;
        $self-&gt;cleanup();
    }
</pre> <h3>Introspection and internals</h3>
<p>You can retrieve an unsorted list of valid attributes known to Class::Tiny for a class and its superclasses with the &quot;get_all_attributes_for&quot; class method.</p>

<pre>    my @attrs = Class::Tiny-&gt;get_all_attributes_for(&quot;Employee&quot;);
    # returns qw/name ssn timestamp/
</pre>
<p>Likewise, a hash reference of all valid attributes and default values (or code references) may be retrieved with the &quot;get_all_attribute_defaults_for&quot; class method. Any attributes without a default will be &quot;undef&quot;.</p>

<pre>    my $def = Class::Tiny-&gt;get_all_attribute_defaults_for(&quot;Employee&quot;);
    # returns {
    #   name =&gt; undef,
    #   ssn =&gt; undef
    #   timestamp =&gt; $coderef
    # }
</pre>
<p>The &quot;import&quot; method uses two class methods, &quot;prepare_class&quot; and &quot;create_attributes&quot; to set up the @ISA array and attributes. Anyone attempting to extend Class::Tiny itself should use these instead of mocking up a call to &quot;import&quot;.</p>
<p>When the first object is created, linearized @ISA, the valid attribute list and various subroutine references are cached for speed. Ensure that all inheritance and methods are in place before creating objects. (You don't want to be changing that once you create objects anyway, right?)</p> <h2>RATIONALE</h2> <h3>Why this instead of Object::Tiny or Class::Accessor or something else?</h3>
<p>I wanted something so simple that it could potentially be used by core Perl modules I help maintain (or hope to write), most of which either use Class::Struct or roll-their-own OO framework each time.</p>
<p>Object::Tiny and Object::Tiny::RW were close to what I wanted, but lacking some features I deemed necessary, and their maintainers have an even more strict philosophy against feature creep than I have.</p>
<p>I also considered Class::Accessor, which has been around a long time and is heavily used, but it, too, lacked features I wanted and did things in ways I considered poor design.</p>
<p>I looked for something else on CPAN, but after checking a dozen class creators I realized I could implement exactly what I wanted faster than I could search CPAN for something merely sufficient.</p>
<p>In general, compared to most things on CPAN (other than Object::Tiny), Class::Tiny is smaller in implementation and simpler in API.</p>
<p>Specifically, here is how Class::Tiny (&quot;C::T&quot;) compares to Object::Tiny (&quot;O::T&quot;) and Class::Accessor (&quot;C::A&quot;):</p>

<pre> FEATURE                            C::T    O::T      C::A
 --------------------------------------------------------------
 attributes defined via import      yes     yes       no
 read/write accessors               yes     no        yes
 lazy attribute defaults            yes     no        no
 provides new                       yes     yes       yes
 provides DESTROY                   yes     no        no
 new takes either hashref or list   yes     no (list) no (hash)
 Moo(se)-like BUILD/DEMOLISH        yes     no        no
 Moo(se)-like BUILDARGS             yes     no        no
 no extraneous methods via @ISA     yes     yes       no
</pre> <h3>Why this instead of Moose or Moo?</h3>
<p>Moose and Moo are both excellent OO frameworks. Moose offers a powerful meta-object protocol (MOP), but is slow to start up and has about 30 non-core dependencies including XS modules. Moo is faster to start up and has about 10 pure Perl dependencies but provides no true MOP, relying instead on its ability to transparently upgrade Moo to Moose when Moose's full feature set is required.</p>
<p>By contrast, Class::Tiny has no MOP and has <b>zero</b> non-core dependencies for Perls in the support window. It has far less code, less complexity and no learning curve. If you don't need or can't afford what Moo or Moose offer, this is intended to be a reasonable fallback.</p>
<p>That said, Class::Tiny offers Moose-like conventions for things like &quot;BUILD&quot; and &quot;DEMOLISH&quot; for some minimal interoperability and an easier upgrade path.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>Gelu Lupas &lt;gelu@devnull.ro&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
