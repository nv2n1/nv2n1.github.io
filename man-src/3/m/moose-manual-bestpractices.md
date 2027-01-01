---
title: "Moose::Manual::BestPractices(3)"
name: "moose-manual-bestpractices"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-bestpractices/"
description: "Moose::Manual::BestPractices – Get the most out of Moose"
---

<p>Moose::Manual::BestPractices – Get the most out of Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>RECOMMENDATIONS</h2>
<p>Moose has a lot of features, and there's definitely more than one way to do it. However, we think that picking a subset of these features and using them consistently makes everyone's life easier.</p>
<p>Of course, as with any list of &quot;best practices&quot;, these are really just opinions. Feel free to ignore us.</p> <h3>&quot;namespace::autoclean&quot; and immutabilize</h3>
<p>We recommend that you remove the Moose sugar and end your Moose class definitions by making your class immutable.</p>

<pre>  package Person;
  use Moose;
  use namespace::autoclean;
  # extends, roles, attributes, etc.
  # methods
  __PACKAGE__-&gt;meta-&gt;make_immutable;
  1;
</pre>
<p>The &quot;use namespace::autoclean&quot; bit is simply good code hygiene, as it removes imported symbols from your class's namespace at the end of your package's compile cycle, including Moose keywords. Once the class has been built, these keywords are not needed. (This is preferred to placing &quot;no Moose&quot; at the end of your package).</p>
<p>The &quot;make_immutable&quot; call allows Moose to speed up a lot of things, most notably object construction. The trade-off is that you can no longer change the class definition.</p> <h3>Never override &quot;new&quot;</h3>
<p>Overriding &quot;new&quot; is a very bad practice. Instead, you should use a &quot;BUILD&quot; or &quot;BUILDARGS&quot; methods to do the same thing. When you override &quot;new&quot;, Moose can no longer inline a constructor when your class is immutabilized.</p>
<p>There are two good reasons to override &quot;new&quot;. One, you are writing a MooseX extension that provides its own Moose::Object subclass <i>and</i> a subclass of Moose::Meta::Method::Constructor to inline the constructor. Two, you are subclassing a non-Moose parent.</p>
<p>If you know how to do that, you know when to ignore this best practice ;)</p> <h3>Always call the original/parent &quot;BUILDARGS&quot;</h3>
<p>If you &quot;override&quot; the &quot;BUILDARGS&quot; method in your class, make sure to play nice and call super() to handle cases you're not checking for explicitly.</p>
<p>The default &quot;BUILDARGS&quot; method in Moose::Object handles both a list and hashref of named parameters correctly, and also checks for a <i>non-hashref</i> single argument.</p> <h3>Provide defaults whenever possible, otherwise use &quot;required&quot;</h3>
<p>When your class provides defaults, this makes constructing new objects simpler. If you cannot provide a default, consider making the attribute &quot;required&quot;.</p>
<p>If you don't do either, an attribute can simply be left unset, increasing the complexity of your object, because it has more possible states that you or the user of your class must account for.</p> <h3>Use &quot;builder&quot; instead of &quot;default&quot; most of the time</h3>
<p>Builders can be inherited, they have explicit names, and they're just plain cleaner.</p>
<p>However, <i>do</i> use a default when the default is a non-reference, <i>or</i> when the default is simply an empty reference of some sort.</p>
<p>Also, keep your builder methods private.</p> <h3>Be &quot;lazy&quot;</h3>
<p>Lazy is good, and often solves initialization ordering problems. It's also good for deferring work that may never have to be done. Make your attributes &quot;lazy&quot; unless they're &quot;required&quot; or have trivial defaults.</p> <h3>Consider keeping clearers and predicates private</h3>
<p>Does everyone <i>really</i> need to be able to clear an attribute? Probably not. Don't expose this functionality outside your class by default.</p>
<p>Predicates are less problematic, but there's no reason to make your public API bigger than it has to be.</p> <h3>Avoid &quot;lazy_build&quot;</h3>
<p>As described above, you rarely actually need a clearer or a predicate. &quot;lazy_build&quot; adds both to your public API, which exposes you to use cases that you must now test for. It's much better to avoid adding them until you really need them - use explicit &quot;lazy&quot; and &quot;builder&quot; options instead.</p> <h3>Default to read-only, and consider keeping writers private</h3>
<p>Making attributes mutable just means more complexity to account for in your program. The alternative to mutable state is to encourage users of your class to simply make new objects as needed.</p>
<p>If you <i>must</i> make an attribute read-write, consider making the writer a separate private method. Narrower APIs are easy to maintain, and mutable state is trouble.</p>
<p>In order to declare such attributes, provide a private &quot;writer&quot; parameter:</p>

<pre>    has pizza =&gt; (
        is     =&gt; 'ro',
        isa    =&gt; 'Pizza',
        writer =&gt; '_pizza',
    );
</pre> <h3>Think twice before changing an attribute's type in a subclass</h3>
<p>Down this path lies great confusion. If the attribute is an object itself, at least make sure that it has the same interface as the type of object in the parent class.</p> <h3>Don't use the &quot;initializer&quot; feature</h3>
<p>Don't know what we're talking about? That's fine.</p> <h3>Use Moose::Meta::Attribute::Native traits instead of &quot;auto_deref&quot;</h3>
<p>The &quot;auto_deref&quot; feature is a bit troublesome. Directly exposing a complex attribute is ugly. Instead, consider using Moose::Meta::Attribute::Native traits to define an API that only exposes the necessary pieces of functionality.</p> <h3>Always call &quot;inner&quot; in the most specific subclass</h3>
<p>When using &quot;augment&quot; and &quot;inner&quot;, we recommend that you call &quot;inner&quot; in the most specific subclass of your hierarchy. This makes it possible to subclass further and extend the hierarchy without changing the parents.</p> <h3>Namespace your types</h3>
<p>Use some sort of namespacing convention for type names. We recommend something like &quot;MyApp::Type::Foo&quot;. We also recommend considering MooseX::Types.</p> <h3>Do not coerce Moose built-ins directly</h3>
<p>If you define a coercion for a Moose built-in like &quot;ArrayRef&quot;, this will affect every application in the Perl interpreter that uses this type.</p>

<pre>    # very naughty!
    coerce 'ArrayRef'
        =&gt; from Str
        =&gt; via { [ split /,/ ] };
</pre>
<p>Instead, create a subtype and coerce that:</p>

<pre>    subtype 'My::ArrayRef' =&gt; as 'ArrayRef';
    coerce 'My::ArrayRef'
        =&gt; from 'Str'
        =&gt; via { [ split /,/ ] };
</pre> <h3>Do not coerce class names directly</h3>
<p>Just as with Moose built-in types, a class type is global for the entire interpreter. If you add a coercion for that class name, it can have magical side effects elsewhere:</p>

<pre>    # also very naughty!
    coerce 'HTTP::Headers'
        =&gt; from 'HashRef'
        =&gt; via { HTTP::Headers-&gt;new( %{$_} ) };
</pre>
<p>Instead, we can create an &quot;empty&quot; subtype for the coercion:</p>

<pre>    subtype 'My::HTTP::Headers' =&gt; as class_type('HTTP::Headers');
    coerce 'My::HTTP::Headers'
        =&gt; from 'HashRef'
        =&gt; via { HTTP::Headers-&gt;new( %{$_} ) };
</pre> <h3>Use coercion instead of unions</h3>
<p>Consider using a type coercion instead of a type union. This was covered in Moose::Manual::Types.</p> <h3>Define all your types in one module</h3>
<p>Define all your types and coercions in one module. This was also covered in Moose::Manual::Types.</p> <h2>BENEFITS OF BEST PRACTICES</h2>
<p>Following these practices has a number of benefits.</p>
<p>It helps ensure that your code will play nice with others, making it more reusable and easier to extend.</p>
<p>Following an accepted set of idioms will make maintenance easier, especially when someone else has to maintain your code. It will also make it easier to get support from other Moose users, since your code will be easier to digest quickly.</p>
<p>Some of these practices are designed to help Moose do the right thing, especially when it comes to immutabilization. This means your code will be faster when immutabilized.</p>
<p>Many of these practices also help get the most out of meta programming. If you used an overridden &quot;new&quot; to do type coercion by hand, rather than defining a real coercion, there is no introspectable metadata. This sort of thing is particularly problematic for MooseX extensions which rely on introspection to do the right thing.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
