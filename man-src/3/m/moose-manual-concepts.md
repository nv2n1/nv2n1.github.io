---
title: "Moose::Manual::Concepts(3)"
name: "moose-manual-concepts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-concepts/"
description: "Moose::Manual::Concepts – Moose OO concepts"
---

<p>Moose::Manual::Concepts – Moose OO concepts</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>MOOSE CONCEPTS (VS &quot;OLD SCHOOL&quot; Perl)</h2>
<p>In the past, you may not have thought too much about the difference between packages and classes, attributes and methods, constructors and methods, etc. With Moose, these are all conceptually separate, though under the hood they're implemented with plain old Perl.</p>
<p>Our meta-object protocol (aka MOP) provides well-defined introspection features for each of those concepts, and Moose in turn provides distinct sugar for each of them. Moose also introduces additional concepts such as roles, method modifiers, and declarative delegation.</p>
<p>Knowing what these concepts mean in Moose-speak, and how they used to be done in old school Perl 5 OO is a good way to start learning to use Moose.</p> <h3>Class</h3>
<p>When you say &quot;use Moose&quot; in a package, you are making your package a class. At its simplest, a class will consist simply of attributes and/or methods. It can also include roles, method modifiers, and more.</p>
<p>A class <i>has</i> zero or more <b>attributes</b>.</p>
<p>A class <i>has</i> zero or more <b>methods</b>.</p>
<p>A class <i>has</i> zero or more superclasses (aka parent classes). A class inherits from its superclass(es).</p>
<p>A class <i>has</i> zero or more <b>method modifiers</b>. These modifiers can apply to its own methods or methods that are inherited from its ancestors.</p>
<p>A class <i>does</i> (and <i>consumes</i>) zero or more <b>roles</b>.</p>
<p>A class <i>has</i> a <b>constructor</b> and a <b>destructor</b>. These are provided for you &quot;for free&quot; by Moose.</p>
<p>The <b>constructor</b> accepts named parameters corresponding to the class's attributes and uses them to initialize an <b>object instance</b>.</p>
<p>A class <i>has</i> a <b>metaclass</b>, which in turn has <b>meta-attributes</b>, <b>meta-methods</b>, and <b>meta-roles</b>. This metaclass <i>describes</i> the class.</p>
<p>A class is usually analogous to a category of nouns, like &quot;People&quot; or &quot;Users&quot;.</p>

<pre>  package Person;
  use Moose;
  # now it's a Moose class!
</pre> <h3>Attribute</h3>
<p>An attribute is a property of the class that defines it. It <i>always</i> has a name, and it <i>may have</i> a number of other properties.</p>
<p>These properties can include a read/write flag, a <b>type</b>, accessor method names, <b>delegations</b>, a default value, and more.</p>
<p>Attributes <i>are not</i> methods, but defining them causes various accessor methods to be created. At a minimum, a normal attribute will have a reader accessor method. Many attributes have other methods, such as a writer method, a clearer method, or a predicate method (&quot;has it been set?&quot;).</p>
<p>An attribute may also define <b>delegations</b>, which will create additional methods based on the delegation mapping.</p>
<p>By default, Moose stores attributes in the object instance, which is a hashref, <i>but this is invisible to the author of a Moose-based</i> <i>class</i>! It is best to think of Moose attributes as &quot;properties&quot; of the <i>opaque</i> <b>object instance</b>. These properties are accessed through well-defined accessor methods.</p>
<p>An attribute is something that the class's members have. For example, People have first and last names. Users have passwords and last login datetimes.</p>

<pre>  has 'first_name' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );
</pre> <h3>Method</h3>
<p>A <b>method</b> is very straightforward. Any subroutine you define in your class is a method.</p>
<p><b>Methods</b> correspond to verbs, and are what your objects can do. For example, a User can login.</p>

<pre>  sub login { ... }
</pre> <h3>Role</h3>
<p>A role is something that a class <i>does</i>. We also say that classes <i>consume</i> roles. For example, a Machine class might do the Breakable role, and so could a Bone class. A role is used to define some concept that cuts across multiple unrelated classes, like &quot;breakability&quot;, or &quot;has a color&quot;.</p>
<p>A role <i>has</i> zero or more <b>attributes</b>.</p>
<p>A role <i>has</i> zero or more <b>methods</b>.</p>
<p>A role <i>has</i> zero or more <b>method modifiers</b>.</p>
<p>A role <i>has</i> zero or more <b>required methods</b>.</p>
<p>A required method is not implemented by the role. Required methods are a way for the role to declare &quot;to use this role you must implement this method&quot;.</p>
<p>A role <i>has</i> zero or more <b>excluded roles</b>.</p>
<p>An excluded role is a role that the role doing the excluding says it cannot be combined with.</p>
<p>Roles are <i>composed</i> into classes (or other roles). When a role is composed into a class, its attributes and methods are &quot;flattened&quot; into the class. Roles <i>do not</i> show up in the inheritance hierarchy. When a role is composed, its attributes and methods appear as if they were defined <i>in the consuming class</i>.</p>
<p>Role are somewhat like mixins or interfaces in other OO languages.</p>

<pre>  package Breakable;
  use Moose::Role;
  requires 'break';
  has 'is_broken' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Bool',
  );
  after 'break' =&gt; sub {
      my $self = shift;
      $self-&gt;is_broken(1);
  };
</pre> <h3>Method modifiers</h3>
<p>A <b>method modifier</b> is a hook that is called when a named method is called. For example, you could say &quot;before calling login(), call this modifier first&quot;. Modifiers come in different flavors like &quot;before&quot;, &quot;after&quot;, &quot;around&quot;, and &quot;augment&quot;, and you can apply more than one modifier to a single method.</p>
<p>Method modifiers are often used as an alternative to overriding a method in a parent class. They are also used in roles as a way of modifying methods in the consuming class.</p>
<p>Under the hood, a method modifier is just a plain old Perl subroutine that gets called before or after (or around, etc.) some named method.</p>

<pre>  before 'login' =&gt; sub {
      my $self = shift;
      my $pw   = shift;
      warn &quot;Called login() with $pw\n&quot;;
  };
</pre> <h3>Type</h3>
<p>Moose also comes with a (miniature) type system. This allows you to define types for attributes. Moose has a set of built-in types based on the types Perl provides in its core, such as &quot;Str&quot;, &quot;Num&quot;, &quot;Bool&quot;, &quot;HashRef&quot;, etc.</p>
<p>In addition, every class name in your application can also be used as a type name.</p>
<p>Finally, you can define your own types with their own constraints. For example, you could define a &quot;PosInt&quot; type, a subtype of &quot;Int&quot; which only allows positive numbers.</p> <h3>Delegation</h3>
<p>Moose attributes provide declarative syntax for defining delegations. A delegation is a method which in turn calls some method on an attribute to do its real work.</p> <h3>Constructor</h3>
<p>A constructor creates an <b>object instance</b> for the class. In old school Perl, this was usually done by defining a method called new() which in turn called &quot;bless&quot; on a reference.</p>
<p>With Moose, this new() method is created for you, and it simply does the right thing. You should never need to define your own constructor!</p>
<p>Sometimes you want to do something whenever an object is created. In those cases, you can provide a BUILD() method in your class. Moose will call this for you after creating a new object.</p> <h3>Destructor</h3>
<p>This is a special method called when an object instance goes out of scope. You can specialize what your class does in this method if you need to, but you usually don't.</p>
<p>With old school Perl 5, this is the DESTROY() method, but with Moose it is the DEMOLISH() method.</p> <h3>Object instance</h3>
<p>An object instance is a specific noun in the class's &quot;category&quot;. For example, one specific Person or User. An instance is created by the class's <b>constructor</b>.</p>
<p>An instance has values for its attributes. For example, a specific person has a first and last name.</p>
<p>In old school Perl 5, this is often a blessed hash reference. With Moose, you should never need to know what your object instance actually is. (Okay, it's usually a blessed hashref with Moose, too.)</p> <h3>Moose vs old school summary</h3>
<ul> <li>Class <p>A package with no introspection other than mucking about in the symbol table.</p> <p>With Moose, you get well-defined declaration and introspection.</p> </li> <li>Attributes <p>Hand-written accessor methods, symbol table hackery, or a helper module like &quot;Class::Accessor&quot;.</p> <p>With Moose, these are declaratively defined, and distinct from methods.</p> </li> <li>Method <p>These are pretty much the same in Moose as in old school Perl.</p> </li> <li>Roles <p>&quot;Class::Trait&quot; or &quot;Class::Role&quot;, or maybe &quot;mixin.pm&quot;.</p> <p>With Moose, they're part of the core feature set, and are introspectable like everything else.</p> </li> <li>Method Modifiers <p>Could only be done through serious symbol table wizardry, and you probably never saw this before (at least in Perl 5).</p> </li> <li>Type <p>Hand-written parameter checking in your new() method and accessors.</p> <p>With Moose, you define types declaratively, and then use them by name with your attributes.</p> </li> <li>Delegation <p>&quot;Class::Delegation&quot; or &quot;Class::Delegator&quot;, but probably even more hand-written code.</p> <p>With Moose, this is also declarative.</p> </li> <li>Constructor <p>A new() method which calls &quot;bless&quot; on a reference.</p> <p>Comes for free when you define a class with Moose.</p> </li> <li>Destructor <p>A DESTROY() method.</p> <p>With Moose, this is called DEMOLISH().</p> </li> <li>Object Instance <p>A blessed reference, usually a hash reference.</p> <p>With Moose, this is an opaque thing which has a bunch of attributes and methods, as defined by its class.</p> </li> <li>Immutabilization <p>Moose comes with a feature called &quot;immutabilization&quot;. When you make your class immutable, it means you're done adding methods, attributes, roles, etc. This lets Moose optimize your class with a bunch of extremely dirty in-place code generation tricks that speed up things like object construction and so on.</p> </li>
</ul> <h2>META WHAT?</h2>
<p>A metaclass is a class that describes classes. With Moose, every class you define gets a meta() method. The meta() method returns a Moose::Meta::Class object, which has an introspection API that can tell you about the class it represents.</p>

<pre>  my $meta = User-&gt;meta();
  for my $attribute ( $meta-&gt;get_all_attributes ) {
      print $attribute-&gt;name(), &quot;\n&quot;;
      if ( $attribute-&gt;has_type_constraint ) {
          print &quot;  type: &quot;, $attribute-&gt;type_constraint-&gt;name, &quot;\n&quot;;
      }
  }
  for my $method ( $meta-&gt;get_all_methods ) {
      print $method-&gt;name, &quot;\n&quot;;
  }
</pre>
<p>Almost every concept we defined earlier has a meta class, so we have Moose::Meta::Class, Moose::Meta::Attribute, Moose::Meta::Method, Moose::Meta::Role, Moose::Meta::TypeConstraint, Moose::Meta::Instance, and so on.</p> <h2>BUT I NEED TO DO IT MY WAY!</h2>
<p>One of the great things about Moose is that if you dig down and find that it does something the &quot;wrong way&quot;, you can change it by extending a metaclass. For example, you can have arrayref based objects, you can make your constructors strict (no unknown parameters allowed!), you can define a naming scheme for attribute accessors, you can make a class a Singleton, and much, much more.</p>
<p>Many of these extensions require surprisingly small amounts of code, and once you've done it once, you'll never have to hand-code &quot;your way of doing things&quot; again. Instead you'll just load your favorite extensions.</p>

<pre>  package MyWay::User;
  use Moose;
  use MooseX::StrictConstructor;
  use MooseX::MyWay;
  has ...;
</pre> <h2>WHAT NEXT?</h2>
<p>So you're sold on Moose. Time to learn how to really use it.</p>
<p>If you want to see how Moose would translate directly into old school Perl 5 OO code, check out Moose::Manual::Unsweetened. This might be helpful for quickly wrapping your brain around some aspects of &quot;the Moose way&quot;.</p>
<p>Or you can skip that and jump straight to Moose::Manual::Classes and the rest of the Moose::Manual.</p>
<p>After that we recommend that you start with the Moose::Cookbook. If you work your way through all the recipes under the basics section, you should have a pretty good sense of how Moose works, and all of its basic OO features.</p>
<p>After that, check out the Role recipes. If you're really curious, go on and read the Meta and Extending recipes, but those are mostly there for people who want to be Moose wizards and extend Moose itself.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
