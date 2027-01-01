---
title: "Moose::Manual::MooseX(3)"
name: "moose-manual-moosex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-moosex/"
description: "Moose::Manual::MooseX – Recommended Moose extensions"
---

<p>Moose::Manual::MooseX – Recommended Moose extensions</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>MooseX?</h2>
<p>It's easy to extend and change Moose, and this is part of what makes Moose so powerful. You can use the MOP API to do things your own way, add new features, and generally customize your Moose.</p>
<p>Writing your own extensions does require a good understanding of the meta-model. You can start learning about this with the Moose::Manual::MOP docs. There are also several extension recipes in the Moose::Cookbook.</p>
<p>Explaining how to write extensions is beyond the scope of this manual. Fortunately, lots of people have already written extensions and put them on CPAN for you.</p>
<p>This document covers a few of the ones we like best.</p> <h2>MooseX::AttributeHelpers</h2>
<p>The functionality of this MooseX module has been moved into Moose core. See Moose::Meta::Attribute::Native.</p> <h2>Moose::Autobox</h2>
<p>MooseX::AttributeHelpers, but turned inside out, Moose::Autobox provides methods on both arrays/hashes/etc. but also references to them, using Moose roles, allowing you do to things like:</p>

<pre>  use Moose::Autobox;
  $somebody_elses_object-&gt;orders-&gt;push($order);
</pre>
<p>Lexically scoped and not to everybody's taste, but very handy for sugaring up other people's APIs and your own code.</p> <h2>MooseX::StrictConstructor</h2>
<p>By default, Moose lets you pass any old junk into a class's constructor. If you load MooseX::StrictConstructor, your class will throw an error if it sees something it doesn't recognize;</p>

<pre>  package User;
  use Moose;
  use MooseX::StrictConstructor;
  has 'name';
  has 'email';
  User-&gt;new( name =&gt; 'Bob', emali =&gt; 'bob@example.com' );
</pre>
<p>With MooseX::StrictConstructor, that typo (&quot;emali&quot;) will cause a runtime error. With plain old Moose, the &quot;emali&quot; attribute would be silently ignored.</p> <h2>MooseX::Params::Validate</h2>
<p>We have high hopes for the future of MooseX::Method::Signatures and Moops. However, these modules, while used regularly in production by some of the more insane members of the community, are still marked alpha just in case backwards incompatible changes need to be made.</p>
<p>If you don't want to risk that, for now we recommend the decidedly more clunky (but also faster and simpler) MooseX::Params::Validate. This module lets you apply Moose types and coercions to any method arguments.</p>

<pre>  package User;
  use Moose;
  use MooseX::Params::Validate;
  sub login {
      my $self = shift;
      my ($password)
          = validated_list( \@_, password =&gt; { isa =&gt; 'Str', required =&gt; 1 } );
      ...
  }
</pre> <h2>MooseX::Getopt</h2>
<p>This is a role which adds a &quot;new_with_options&quot; method to your class. This is a constructor that takes the command line options and uses them to populate attributes.</p>
<p>This makes writing a command-line application as a module trivially simple:</p>

<pre>  package App::Foo;
  use Moose;
  with 'MooseX::Getopt';
  has 'input' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      required =&gt; 1
  );
  has 'output' =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; 'Str',
      required =&gt; 1
  );
  sub run { ... }
</pre>
<p>Then in the script that gets run we have:</p>

<pre>  use App::Foo;
  App::Foo-&gt;new_with_options-&gt;run;
</pre>
<p>From the command line, someone can execute the script:</p>

<pre>  foo@example&gt; foo --input /path/to/input --output /path/to/output
</pre> <h2>MooseX::Singleton</h2>
<p>To be honest, using a singleton is just a way to have a magic global variable in languages that don't actually have global variables.</p>
<p>In perl, you can just as easily use a global. However, if your colleagues are Java-infected, they might prefer a singleton. Also, if you have an existing class that <i>isn't</i> a singleton but should be, using MooseX::Singleton is the easiest way to convert it.</p>

<pre>  package Config;
  use MooseX::Singleton; # instead of Moose
  has 'cache_dir' =&gt; ( ... );
</pre>
<p>It's that simple.</p> <h2>EXTENSIONS TO CONSIDER</h2>
<p>There are literally dozens of other extensions on CPAN. This is a list of extensions that you might find useful, but we're not quite ready to endorse just yet.</p> <h3>MooseX::Declare</h3>
<p>MooseX::Declare is based on Devel::Declare, a giant bag of crack originally implemented by mst with the goal of upsetting the perl core developers so much by its very existence that they implemented proper keyword handling in the core.</p>
<p>As of perl5 version 14, this goal has been achieved, and modules such as Devel::CallParser, Function::Parameters, and Keyword::Simple provide mechanisms to mangle perl syntax that don't require hallucinogenic drugs to interpret the error messages they produce.</p>
<p>If you want to use declarative syntax in new code, please for the love of kittens get yourself a recent perl and look at Moops instead.</p> <h3>MooseX::Types</h3>
<p>This extension helps you build a type library for your application. It also lets you predeclare type names and use them as barewords.</p>

<pre>  use MooseX::Types -declare =&gt; ['PositiveInt'];
  use MooseX::Types::Moose 'Int';
  subtype PositiveInt,
      as Int,
      where { $_ &gt; 0 },
      message { &quot;Int is not larger than 0&quot; };
</pre>
<p>One nice feature is that those bareword names are actually namespaced in Moose's type registry, so multiple applications can use the same bareword names, even if the type definitions differ.</p> <h3>MooseX::Types::Structured</h3>
<p>This extension builds on top of MooseX::Types to let you declare complex data structure types.</p>

<pre>  use MooseX::Types -declare =&gt; [ qw( Name Color ) ];
  use MooseX::Types::Moose qw(Str Int);
  use MooseX::Types::Structured qw(Dict Tuple Optional);
  subtype Name
      =&gt; as Dict[ first =&gt; Str, middle =&gt; Optional[Str], last =&gt; Str ];
  subtype Color
      =&gt; as Tuple[ Int, Int, Int, Optional[Int] ];
</pre>
<p>Of course, you could always use objects to represent these sorts of things too.</p> <h3>MooseX::ClassAttribute</h3>
<p>This extension provides class attributes for Moose classes. The declared class attributes are introspectable just like regular Moose attributes.</p>

<pre>  package User;
  use Moose;
  use MooseX::ClassAttribute;
  has 'name' =&gt; ( ... );
  class_has 'Cache' =&gt; ( ... );
</pre>
<p>Note however that this class attribute does <i>not</i> inherit like a Class::Data::Inheritable or similar attribute - calling</p>

<pre>  $subclass-&gt;Cache($cache);
</pre>
<p>will set it for the superclass as well. Additionally, class data is usually The Wrong Thing To Do in a strongly OO program since it makes testing a lot harder - consider carefully whether you'd be better off with an object that's passed around instead.</p> <h3>MooseX::Daemonize</h3>
<p>This is a role that provides a number of methods useful for creating a daemon, including methods for starting and stopping, managing a PID file, and signal handling.</p> <h3>MooseX::Role::Parameterized</h3>
<p>If you find yourself wanting a role that customizes itself for each consumer, this is the tool for you. With this module, you can create a role that accepts parameters and generates attributes, methods, etc. on a customized basis for each consumer.</p> <h3>MooseX::POE</h3>
<p>This is a small wrapper that ties together a Moose class with &quot;POE::Session&quot;, and gives you an &quot;event&quot; sugar function to declare event handlers.</p> <h3>MooseX::FollowPBP</h3>
<p>Automatically names all accessors <i>Perl Best Practices</i>-style, &quot;get_size&quot; and &quot;set_size&quot;.</p> <h3>MooseX::SemiAffordanceAccessor</h3>
<p>Automatically names all accessors with an explicit set and implicit get, &quot;size&quot; and &quot;set_size&quot;.</p> <h3>MooseX::NonMoose</h3>
<p>MooseX::NonMoose allows for easily subclassing non-Moose classes with Moose, taking care of the annoying details connected with doing this, such as setting up proper inheritance from Moose::Object and installing (and inlining, at make_immutable time) a constructor that makes sure things like BUILD methods are called.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
