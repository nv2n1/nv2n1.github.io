---
title: "Moose::Manual::Types(3)"
name: "moose-manual-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-types/"
description: "Moose::Manual::Types – Moose's type system"
---

<p>Moose::Manual::Types – Moose's type system</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>TYPES IN PERL?</h2>
<p>Moose provides its own type system for attributes. You can also use these types to validate method parameters with the help of a MooseX module.</p>
<p>Moose's type system is based on a combination of Perl 5's own <i>implicit</i> types and some Perl 6 concepts. You can create your own subtypes with custom constraints, making it easy to express any sort of validation.</p>
<p>Types have names, and you can re-use them by name, making it easy to share types throughout a large application.</p>
<p>However, this is not a &quot;real&quot; type system. Moose does not magically make Perl start associating types with variables. This is just an advanced parameter checking system which allows you to associate a name with a constraint.</p>
<p>That said, it's still pretty damn useful, and we think it's one of the things that makes Moose both fun and powerful. Taking advantage of the type system makes it much easier to ensure that you are getting valid data, and it also contributes greatly to code maintainability.</p> <h2>THE TYPES</h2>
<p>The basic Moose type hierarchy looks like this</p>

<pre>  Any
      Item
          Bool
          Maybe[`a]
          Undef
          Defined
              Value
                  Str
                      Num
                          Int
                      ClassName
                      RoleName
              Ref
                  ScalarRef[`a]
                  ArrayRef[`a]
                  HashRef[`a]
                  CodeRef
                  RegexpRef
                  GlobRef
                  FileHandle
                  Object
</pre>
<p>In practice, the only difference between &quot;Any&quot; and &quot;Item&quot; is conceptual. &quot;Item&quot; is used as the top-level type in the hierarchy.</p>
<p>The rest of these types correspond to existing Perl concepts. In particular:</p>
<ul> <li>&quot;Bool&quot; accepts 1 for true, and undef, 0, or the empty string as false.</li> <li>&quot;Maybe[`a]&quot; accepts either &quot;`a&quot; or &quot;undef&quot;.</li> <li>&quot;Num&quot; accepts integers, floating point numbers (both in decimal notation &amp; exponential notation), 0, .0, 0.0 etc. It doesn't accept numbers with whitespace, Inf, Infinity, &quot;0 but true&quot;, NaN &amp; other such strings.</li> <li>&quot;ClassName&quot; and &quot;RoleName&quot; accept strings that are either the name of a class or the name of a role. The class/role must already be loaded when the constraint is checked.</li> <li>&quot;FileHandle&quot; accepts either an IO::Handle object or a builtin perl filehandle (see &quot;openhandle&quot; in Scalar::Util).</li> <li>&quot;Object&quot; accepts any blessed reference.</li>
</ul>
<p>The types followed by &quot;[`a]&quot; can be parameterized. So instead of just plain &quot;ArrayRef&quot; we can say that we want &quot;ArrayRef[Int]&quot; instead. We can even do something like &quot;HashRef[ArrayRef[Str]]&quot;.</p>
<p>The &quot;Maybe[`a]&quot; type deserves a special mention. Used by itself, it doesn't really mean anything (and is equivalent to &quot;Item&quot;). When it is parameterized, it means that the value is either &quot;undef&quot; or the parameterized type. So &quot;Maybe[Int]&quot; means an integer or &quot;undef&quot;.</p>
<p>For more details on the type hierarchy, see Moose::Util::TypeConstraints.</p> <h2>WHAT IS A TYPE?</h2>
<p>It's important to realize that types are not classes (or packages). Types are just objects (Moose::Meta::TypeConstraint objects, to be exact) with a name and a constraint. Moose maintains a global type registry that lets it convert names like &quot;Num&quot; into the appropriate object.</p>
<p>However, class names <i>can be</i> type names. When you define a new class using Moose, it defines an associated type name behind the scenes:</p>

<pre>  package MyApp::User;
  use Moose;
</pre>
<p>Now you can use 'MyApp::User' as a type name:</p>

<pre>  has creator =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'MyApp::User',
  );
</pre>
<p>However, for non-Moose classes there's no magic. You may have to explicitly declare the class type. This is a bit muddled because Moose assumes that any unknown type name passed as the &quot;isa&quot; value for an attribute is a class. So this works:</p>

<pre>  has 'birth_date' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'DateTime',
  );
</pre>
<p>In general, when Moose is presented with an unknown name, it assumes that the name is a class:</p>

<pre>  subtype 'ModernDateTime'
      =&gt; as 'DateTime'
      =&gt; where { $_-&gt;year() &gt;= 1980 }
      =&gt; message { 'The date you provided is not modern enough' };
  has 'valid_dates' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; 'ArrayRef[DateTime]',
  );
</pre>
<p>Moose will assume that &quot;DateTime&quot; is a class name in both of these instances.</p> <h2>SUBTYPES</h2>
<p>Moose uses subtypes in its built-in hierarchy. For example, &quot;Int&quot; is a child of &quot;Num&quot;.</p>
<p>A subtype is defined in terms of a parent type and a constraint. Any constraints defined by the parent(s) will be checked first, followed by constraints defined by the subtype. A value must pass <i>all</i> of these checks to be valid for the subtype.</p>
<p>Typically, a subtype takes the parent's constraint and makes it more specific.</p>
<p>A subtype can also define its own constraint failure message. This lets you do things like have an error &quot;The value you provided (20), was not a valid rating, which must be a number from 1-10.&quot; This is much friendlier than the default error, which just says that the value failed a validation check for the type. The default error can, however, be made more friendly by installing Devel::PartialDump (version 0.14 or higher), which Moose will use if possible to display the invalid value.</p>
<p>Here's a simple (and useful) subtype example:</p>

<pre>  subtype 'PositiveInt',
      as 'Int',
      where { $_ &gt; 0 },
      message { &quot;The number you provided, $_, was not a positive number&quot; };
</pre>
<p>Note that the sugar functions for working with types are all exported by Moose::Util::TypeConstraints.</p> <h2>TYPE NAMES</h2>
<p>Type names are global throughout the current Perl interpreter. Internally, Moose maps names to type objects via a registry.</p>
<p>If you have multiple apps or libraries all using Moose in the same process, you could have problems with collisions. We recommend that you prefix names with some sort of namespace indicator to prevent these sorts of collisions.</p>
<p>For example, instead of calling a type &quot;PositiveInt&quot;, call it &quot;MyApp::Type::PositiveInt&quot; or &quot;MyApp::Types::PositiveInt&quot;. We recommend that you centralize all of these definitions in a single package, &quot;MyApp::Types&quot;, which can be loaded by other classes in your application.</p>
<p>However, before you do this, you should look at the MooseX::Types module. This module makes it easy to create a &quot;type library&quot; module, which can export your types as perl constants.</p>

<pre>  has 'counter' =&gt; (is =&gt; 'rw', isa =&gt; PositiveInt);
</pre>
<p>This lets you use a short name rather than needing to fully qualify the name everywhere. It also allows you to easily create parameterized types:</p>

<pre>  has 'counts' =&gt; (is =&gt; 'ro', isa =&gt; HashRef[PositiveInt]);
</pre>
<p>This module will check your names at compile time, and is generally more robust than the string type parsing for complex cases.</p> <h2>COERCION</h2>
<p>A coercion lets you tell Moose to automatically convert one type to another.</p>

<pre>  subtype 'ArrayRefOfInts',
      as 'ArrayRef[Int]';
  coerce 'ArrayRefOfInts',
      from 'Int',
      via { [ $_ ] };
</pre>
<p>You'll note that we created a subtype rather than coercing &quot;ArrayRef[Int]&quot; directly. It's a bad idea to add coercions to the raw built in types.</p>
<p>Coercions are global, just like type names, so a coercion applied to a built in type is seen by all modules using Moose types. This is <i>another</i> reason why it is good to namespace your types.</p>
<p>Moose will <i>never</i> try to coerce a value unless you explicitly ask for it. This is done by setting the &quot;coerce&quot; attribute option to a true value:</p>

<pre>  package Foo;
  has 'sizes' =&gt; (
      is     =&gt; 'ro',
      isa    =&gt; 'ArrayRefOfInts',
      coerce =&gt; 1,
  );
  Foo-&gt;new( sizes =&gt; 42 );
</pre>
<p>This code example will do the right thing, and the newly created object will have &quot;[ 42 ]&quot; as its &quot;sizes&quot; attribute.</p> <h3>Deep coercion</h3>
<p>Deep coercion is the coercion of type parameters for parameterized types. Let's take these types as an example:</p>

<pre>  subtype 'HexNum',
      as 'Str',
      where { /[a-f0-9]/i };
  coerce 'Int',
      from 'HexNum',
      via { hex $_ };
  has 'sizes' =&gt; (
      is     =&gt; 'ro',
      isa    =&gt; 'ArrayRef[Int]',
      coerce =&gt; 1,
  );
</pre>
<p>If we try passing an array reference of hex numbers for the &quot;sizes&quot; attribute, Moose will not do any coercion.</p>
<p>However, you can define a set of subtypes to enable coercion between two parameterized types.</p>

<pre>  subtype 'ArrayRefOfHexNums',
      as 'ArrayRef[HexNum]';
  subtype 'ArrayRefOfInts',
      as 'ArrayRef[Int]';
  coerce 'ArrayRefOfInts',
      from 'ArrayRefOfHexNums',
      via { [ map { hex } @{$_} ] };
  Foo-&gt;new( sizes =&gt; [ 'a1', 'ff', '22' ] );
</pre>
<p>Now Moose will coerce the hex numbers to integers.</p>
<p>Moose does not attempt to chain coercions, so it will not coerce a single hex number. To do that, we need to define a separate coercion:</p>

<pre>  coerce 'ArrayRefOfInts',
      from 'HexNum',
      via { [ hex $_ ] };
</pre>
<p>Yes, this can all get verbose, but coercion is tricky magic, and we think it's best to make it explicit.</p> <h2>TYPE UNIONS</h2>
<p>Moose allows you to say that an attribute can be of two or more disparate types. For example, we might allow an &quot;Object&quot; or &quot;FileHandle&quot;:</p>

<pre>  has 'output' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Object | FileHandle',
  );
</pre>
<p>Moose actually parses that string and recognizes that you are creating a type union. The &quot;output&quot; attribute will accept any sort of object, as well as an unblessed file handle. It is up to you to do the right thing for each of them in your code.</p>
<p>Whenever you use a type union, you should consider whether or not coercion might be a better answer.</p>
<p>For our example above, we might want to be more specific, and insist that output be an object with a &quot;print&quot; method:</p>

<pre>  duck_type 'CanPrint', [qw(print)];
</pre>
<p>We can coerce file handles to an object that satisfies this condition with a simple wrapper class:</p>

<pre>  package FHWrapper;
  use Moose;
  has 'handle' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'FileHandle',
  );
  sub print {
      my $self = shift;
      my $fh   = $self-&gt;handle();
      print {$fh} @_;
  }
</pre>
<p>Now we can define a coercion from &quot;FileHandle&quot; to our wrapper class:</p>

<pre>  coerce 'CanPrint'
      =&gt; from 'FileHandle'
      =&gt; via { FHWrapper-&gt;new( handle =&gt; $_ ) };
  has 'output' =&gt; (
      is     =&gt; 'rw',
      isa    =&gt; 'CanPrint',
      coerce =&gt; 1,
  );
</pre>
<p>This pattern of using a coercion instead of a type union will help make your class internals simpler.</p> <h2>TYPE CREATION HELPERS</h2>
<p>The Moose::Util::TypeConstraints module exports a number of helper functions for creating specific kinds of types. These include &quot;class_type&quot;, &quot;role_type&quot;, &quot;maybe_type&quot;, and &quot;duck_type&quot;. See the docs for details.</p>
<p>One helper worth noting is &quot;enum&quot;, which allows you to create a subtype of &quot;Str&quot; that only allows the specified values:</p>

<pre>  enum 'RGB', [qw( red green blue )];
</pre>
<p>This creates a type named &quot;RGB&quot;.</p> <h2>ANONYMOUS TYPES</h2>
<p>All of the type creation functions return a type object. This type object can be used wherever you would use a type name, as a parent type, or as the value for an attribute's &quot;isa&quot; option:</p>

<pre>  has 'size' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; subtype( 'Int' =&gt; where { $_ &gt; 0 } ),
  );
</pre>
<p>This is handy when you want to create a one-off type and don't want to &quot;pollute&quot; the global namespace registry.</p> <h2>VALIDATING METHOD PARAMETERS</h2>
<p>Moose does not provide any means of validating method parameters. However, there are several MooseX extensions on CPAN which let you do this.</p>
<p>The simplest and least sugary is Params::ValidationCompiler. This lets you validate a set of named parameters using Moose types:</p>

<pre>  use Moose::Util::TypeConstraints qw( find_type_constraint );
  use Params::ValidationCompiler qw( validation_for );
  {
      my $validator = validation_for(
          params =&gt; {
              foo =&gt; { type =&gt; find_type_constraint('Int') },
              bar =&gt; {
                  type     =&gt; find_type_constraint('Str'),
                  optional =&gt; 1,
              },
              baz =&gt; {
                  type    =&gt; find_type_constraint('Int'),
                  default =&gt; 42,
              },
          },
      );
      sub foo {
          my %args = $validator-&gt;(@_);
      }
}
</pre>
<p>Params::ValidationCompiler also supports coercions.</p>
<p>There are several more powerful extensions that support method parameter validation using Moose types, including Moops, which gives you a full-blown &quot;method&quot; keyword.</p>

<pre>  method morning ( Str $name ) {
      $self-&gt;say(&quot;Good morning ${name}!&quot;);
  }
</pre> <h2>LOAD ORDER ISSUES</h2>
<p>Because Moose types are defined at runtime, you may run into load order problems. In particular, you may want to use a class's type constraint before that type has been defined.</p>
<p>In order to ameliorate this problem, we recommend defining <i>all</i> of your custom types in one module, &quot;MyApp::Types&quot;, and then loading this module in all of your other modules.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
