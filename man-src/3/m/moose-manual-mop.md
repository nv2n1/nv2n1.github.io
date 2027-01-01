---
title: "Moose::Manual::MOP(3)"
name: "moose-manual-mop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-mop/"
description: "Moose::Manual::MOP – The Moose (and Class::MOP) meta API"
---

<p>Moose::Manual::MOP – The Moose (and Class::MOP) meta API</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>INTRODUCTION</h2>
<p>Moose provides a powerful introspection API built on top of &quot;Class::MOP&quot;. &quot;MOP&quot; stands for Meta-Object Protocol. In plainer English, a MOP is an API for performing introspection on classes, attributes, methods, and so on.</p>
<p>In fact, it is &quot;Class::MOP&quot; that provides many of Moose's core features, including attributes, before/after/around method modifiers, and immutability. In most cases, Moose takes an existing &quot;Class::MOP&quot; class and subclasses it to add additional features. Moose also adds some entirely new features of its own, such as roles, the augment modifier, and types.</p>
<p>If you're interested in the MOP, it's important to know about &quot;Class::MOP&quot; so you know what docs to read. Often, the introspection method that you're looking for is defined in a &quot;Class::MOP&quot; class, rather than Moose itself.</p>
<p>The MOP provides more than just <i>read-only</i> introspection. It also lets you add attributes and methods, apply roles, and much more. In fact, all of the declarative Moose sugar is simply a thin layer on top of the MOP API.</p>
<p>If you want to write Moose extensions, you'll need to learn some of the MOP API. The introspection methods are also handy if you want to generate docs or inheritance graphs, or do some other runtime reflection.</p>
<p>This document is not a complete reference for the meta API. We're just going to cover some of the highlights, and give you a sense of how it all works. To really understand it, you'll have to read a lot of other docs, and possibly even dig into the Moose guts a bit.</p> <h2>GETTING STARTED</h2>
<p>The usual entry point to the meta API is through a class's metaclass object, which is a Moose::Meta::Class. This is available by calling the &quot;meta&quot; method on a class or object:</p>

<pre>  package User;
  use Moose;
  my $meta = __PACKAGE__-&gt;meta;
</pre>
<p>The &quot;meta&quot; method is added to a class when it uses Moose.</p>
<p>You can also use &quot;Class::MOP::Class-&gt;initialize($name)&quot; to get a metaclass object for any class. This is safer than calling &quot;$class-&gt;meta&quot; when you're not sure that the class has a meta method.</p>
<p>The &quot;Class::MOP::Class-&gt;initialize&quot; constructor will return an existing metaclass if one has already been created (via Moose or some other means). If it hasn't, it will return a new &quot;Class::MOP::Class&quot; object. This will work for classes that use Moose, meta API classes, and classes which don't use Moose at all.</p> <h2>USING THE METACLASS OBJECT</h2>
<p>The metaclass object can tell you about a class's attributes, methods, roles, parents, and more. For example, to look at all of the class's attributes:</p>

<pre>  for my $attr ( $meta-&gt;get_all_attributes ) {
      print $attr-&gt;name, &quot;\n&quot;;
  }
</pre>
<p>The &quot;get_all_attributes&quot; method is documented in &quot;Class::MOP::Class&quot;. For Moose-using classes, it returns a list of Moose::Meta::Attribute objects for attributes defined in the class and its parents.</p>
<p>You can also get a list of methods:</p>

<pre>  for my $method ( $meta-&gt;get_all_methods ) {
      print $method-&gt;fully_qualified_name, &quot;\n&quot;;
  }
</pre>
<p>Now we're looping over a list of Moose::Meta::Method objects. Note that some of these objects may actually be a subclass of Moose::Meta::Method, as Moose uses different classes to represent wrapped methods, delegation methods, constructors, etc.</p>
<p>We can look at a class's parent classes and subclasses:</p>

<pre>  for my $class ( $meta-&gt;linearized_isa ) {
      print &quot;$class\n&quot;;
  }
  for my $subclass ( $meta-&gt;subclasses ) {
      print &quot;$subclass\n&quot;;
  }
</pre>
<p>Note that both these methods return class <i>names</i>, not metaclass objects.</p> <h2>ALTERING CLASSES WITH THE MOP</h2>
<p>The metaclass object can change the class directly, by adding attributes, methods, etc.</p>
<p>As an example, we can add a method to a class:</p>

<pre>  $meta-&gt;add_method( 'say' =&gt; sub { print @_, &quot;\n&quot; } );
</pre>
<p>Or an attribute:</p>

<pre>  $meta-&gt;add_attribute( 'size' =&gt; ( is =&gt; 'rw', isa  =&gt; 'Int' ) );
</pre>
<p>Obviously, this is much more cumbersome than using Perl syntax or Moose sugar for defining methods and attributes, but this API allows for very powerful extensions.</p>
<p>You might remember that we've talked about making classes immutable elsewhere in the manual. This is a good practice. However, once a class is immutable, calling any of these update methods will throw an exception.</p>
<p>You can make a class mutable again simply by calling &quot;$meta-&gt;make_mutable&quot;. Once you're done changing it, you can restore immutability by calling &quot;$meta-&gt;make_immutable&quot;.</p>
<p>However, the most common use for this part of the meta API is as part of Moose extensions. These extensions should assume that they are being run before you make a class immutable.</p> <h2>GOING FURTHER</h2>
<p>If you're interested in extending Moose, we recommend reading all of the &quot;Meta&quot; and &quot;Extending&quot; recipes in the Moose::Cookbook. Those recipes show various practical applications of the MOP.</p>
<p>If you'd like to write your own extensions, one of the best ways to learn more about this is to look at other similar extensions to see how they work. You'll probably also need to read various API docs, including the docs for the various &quot;Moose::Meta::*&quot; and &quot;Class::MOP::*&quot; classes.</p>
<p>Finally, we welcome questions on the Moose mailing list and IRC. Information on the mailing list, IRC, and more references can be found in the Moose.pm docs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
