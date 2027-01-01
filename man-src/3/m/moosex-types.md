---
title: "MooseX::Types(3)"
name: "moosex-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types/"
description: "MooseX::Types – Organise your Moose types in libraries"
---

<p>MooseX::Types – Organise your Moose types in libraries</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>SYNOPSIS</h2>
<h3>Library Definition</h3><pre><code>  package MyLibrary;
  # predeclare our own types
  use MooseX::Types -declare =&gt; [
      qw(
          PositiveInt
          NegativeInt
          ArrayRefOfPositiveInt
          ArrayRefOfAtLeastThreeNegativeInts
          LotsOfInnerConstraints
          StrOrArrayRef
          MyDateTime
          )
  ];
  # import builtin types
  use MooseX::Types::Moose qw/Int HashRef/;
  # type definition.
  subtype PositiveInt,
      as Int,
      where { $_ &gt; 0 },
      message { "Int is not larger than 0" };
  subtype NegativeInt,
      as Int,
      where { $_ &lt; 0 },
      message { "Int is not smaller than 0" };
  # type coercion
  coerce PositiveInt,
      from Int,
          via { 1 };
  # with parameterized constraints.
  subtype ArrayRefOfPositiveInt,
    as ArrayRef[PositiveInt];
  subtype ArrayRefOfAtLeastThreeNegativeInts,
    as ArrayRef[NegativeInt],
    where { scalar(@$_) &gt; 2 };
  subtype LotsOfInnerConstraints,
    as ArrayRef[ArrayRef[HashRef[Int]]];
  # with TypeConstraint Unions
  subtype StrOrArrayRef,
    as Str|ArrayRef;
  # class types
  class_type 'DateTime';
  # or better
  class_type MyDateTime, { class =&gt; 'DateTime' };
  coerce MyDateTime,
    from HashRef,
    via { DateTime-&gt;new(%$_) };
  1;</code></pre><h3>Usage</h3><pre><code>  package Foo;
  use Moose;
  use MyLibrary qw( PositiveInt NegativeInt );
  # use the exported constants as type names
  has 'bar',
      isa    =&gt; PositiveInt,
      is     =&gt; 'rw';
  has 'baz',
      isa    =&gt; NegativeInt,
      is     =&gt; 'rw';
  sub quux {
      my ($self, $value);
      # test the value
      print "positive\n" if is_PositiveInt($value);
      print "negative\n" if is_NegativeInt($value);
      # coerce the value, NegativeInt doesn't have a coercion
      # helper, since it didn't define any coercions.
      $value = to_PositiveInt($value) or die "Cannot coerce";
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>The type system provided by Moose effectively makes all of its builtin type global, as are any types you declare with Moose. This means that every module that declares a type named &quot;PositiveInt&quot; is sharing the same type object. This can be a problem when different parts of the code base want to use the same name for different things.</p>
<p>This package lets you declare types using short names, but behind the scenes it namespaces all your type declarations, effectively prevent name clashes between packages.</p>
<p>This is done by creating a type library module like &quot;MyApp::Types&quot; and then importing types from that module into other modules.</p>
<p>As a side effect, the declaration mechanism allows you to write type names as barewords (really function calls), which catches typos in names at compile time rather than run time.</p>
<p>This module also provides some helper functions for using Moose types outside of attribute declarations.</p>
<p>If you mix string-based names with types created by this module, it will warn, with a few exceptions. If you are declaring a class_type() or role_type() within your type library, or if you use a fully qualified name like &quot;MyApp::Foo&quot;.</p> <h2>LIBRARY DEFINITION</h2>
<p>A MooseX::Types is just a normal Perl module. Unlike Moose itself, it does not install &quot;use strict&quot; and &quot;use warnings&quot; in your class by default, so this is up to you.</p>
<p>The only thing a library is required to do is</p>

<pre>  use MooseX::Types -declare =&gt; \@types;
</pre>
<p>with @types being a list of types you wish to define in this library. This line will install a proper base class in your package as well as the full set of handlers for your declared types. It will then hand control over to Moose::Util::TypeConstraints' &quot;import&quot; method to export the functions you will need to declare your types.</p>
<p>If you want to use Moose' built-in types (e.g. for subtyping) you will want to</p>

<pre>  use MooseX::Types::Moose @types;
</pre>
<p>to import the helpers from the shipped MooseX::Types::Moose library which can export all types that come with Moose.</p>
<p>You will have to define coercions for your types or your library won't export a &quot;to_$type&quot; coercion helper for it.</p>
<p>Note that you currently cannot define types containing &quot;::&quot;, since exporting would be a problem.</p>
<p>You also don't need to use &quot;warnings&quot; and &quot;strict&quot;, since the definition of a library automatically exports those.</p> <h2>LIBRARY USAGE</h2>
<p>You can import the &quot;type helpers&quot; of a library by &quot;use&quot;ing it with a list of types to import as arguments. If you want all of them, use the &quot;:all&quot; tag. For example:</p>

<pre>  use MyLibrary      ':all';
  use MyOtherLibrary qw( TypeA TypeB );
</pre>
<p>MooseX::Types comes with a library of Moose' built-in types called MooseX::Types::Moose.</p>
<p>The exporting mechanism is, since version 0.5, implemented via a wrapper around Sub::Exporter. This means you can do something like this:</p>

<pre>  use MyLibrary TypeA =&gt; { -as =&gt; 'MyTypeA' },
                TypeB =&gt; { -as =&gt; 'MyTypeB' };
</pre> <h2>TYPE HANDLER FUNCTIONS</h2> <h3>$type</h3>
<p>A constant with the name of your type. It contains the type's fully qualified name. Takes no value, as all constants.</p> <h3>is_$type</h3>
<p>This handler takes a value and tests if it is a valid value for this $type. It will return true or false.</p> <h3>to_$type</h3>
<p>A handler that will take a value and coerce it into the $type. It will return a false value if the type could not be coerced.</p>
<p><b>Important Note</b>: This handler will only be exported for types that can do type coercion. This has the advantage that a coercion to a type that has not defined any coercions will lead to a compile-time error.</p> <h2>WRAPPING A LIBRARY</h2>
<p>You can define your own wrapper subclasses to manipulate the behaviour of a set of library exports. Here is an example:</p>

<pre>  package MyWrapper;
  use strict;
  use MRO::Compat;
  use base 'MooseX::Types::Wrapper';
  sub coercion_export_generator {
      my $class = shift;
      my $code = $class-&gt;next::method(@_);
      return sub {
          my $value = $code-&gt;(@_);
          warn &quot;Coercion returned undef!&quot;
              unless defined $value;
          return $value;
      };
  }
  1;
</pre>
<p>This class wraps the coercion generator (e.g., to_Int()) and warns if a coercion returned an undefined value. You can wrap any library with this:</p>

<pre>  package Foo;
  use strict;
  use MyWrapper MyLibrary =&gt; [qw( Foo Bar )],
                Moose     =&gt; [qw( Str Int )];
  ...
  1;
</pre>
<p>The &quot;Moose&quot; library name is a special shortcut for MooseX::Types::Moose.</p> <h3>Generator methods you can overload</h3>
<dl> 
<dt>type_export_generator( $short, $full )</dt> 
<dd>Creates a closure returning the type's Moose::Meta::TypeConstraint object.</dd> 
<dt>check_export_generator( $short, $full, $undef_message )</dt> 
<dd>This creates the closure used to test if a value is valid for this type.</dd> 
<dt>coercion_export_generator( $short, $full, $undef_message )</dt> 
<dd>This is the closure that's doing coercions.</dd>
</dl> <h3>Provided Parameters</h3>
<dl> 
<dt>$short</dt> 
<dd>The short, exported name of the type.</dd> 
<dt>$full</dt> 
<dd>The fully qualified name of this type as Moose knows it.</dd> 
<dt>$undef_message</dt> 
<dd>A message that will be thrown when type functionality is used but the type does not yet exist.</dd>
</dl> <h2>RECURSIVE SUBTYPES</h2>
<p>As of version 0.08, MooseX::Types has experimental support for Recursive subtypes. This will allow:</p>

<pre>    subtype Tree() =&gt; as HashRef[Str|Tree];
</pre>
<p>Which validates things like:</p>

<pre>    {key=&gt;'value'};
    {key=&gt;{subkey1=&gt;'value', subkey2=&gt;'value'}}
</pre>
<p>And so on. This feature is new and there may be lurking bugs so don't be afraid to hunt me down with patches and test cases if you have trouble.</p> <h2>NOTES REGARDING TYPE UNIONS</h2>
<p>MooseX::Types uses MooseX::Types::TypeDecorator to do some overloading which generally allows you to easily create union types:</p>

<pre>  subtype StrOrArrayRef,
      as Str|ArrayRef;
</pre>
<p>As with parameterized constraints, this overloading extends to modules using the types you define in a type library.</p>

<pre>  use Moose;
  use MooseX::Types::Moose qw(HashRef Int);
  has 'attr' =&gt; ( isa =&gt; HashRef | Int );
</pre>
<p>And everything should just work as you'd think.</p> <h2>METHODS</h2> <h3>import</h3>
<p>Installs the MooseX::Types::Base class into the caller and exports types according to the specification described in &quot;LIBRARY DEFINITION&quot;. This will continue to Moose::Util::TypeConstraints' &quot;import&quot; method to export helper functions you will need to declare your types.</p> <h3>type_export_generator</h3>
<p>Generate a type export, e.g. Int(). This will return either a Moose::Meta::TypeConstraint object, or alternatively a MooseX::Types::UndefinedType object if the type was not yet defined.</p> <h3>create_arged_type_constraint ($name, @args)</h3>
<p>Given a String $name with @args find the matching type constraint and parameterize it with @args.</p> <h3>create_base_type_constraint ($name)</h3>
<p>Given a String $name, find the matching type constraint.</p> <h3>create_type_decorator ($type_constraint)</h3>
<p>Given a $type_constraint, return a lightweight MooseX::Types::TypeDecorator instance.</p> <h3>coercion_export_generator</h3>
<p>This generates a coercion handler function, e.g. to_Int($value).</p> <h3>check_export_generator</h3>
<p>Generates a constraint check closure, e.g. is_Int($value).</p> <h2>CAVEATS</h2>
<p>The following are lists of gotchas and their workarounds for developers coming from the standard string based type constraint names</p> <h3>Uniqueness</h3>
<p>A library makes the types quasi-unique by prefixing their names with (by default) the library package name. If you're only using the type handler functions provided by MooseX::Types, you shouldn't ever have to use a type's actual full name.</p> <h3>Argument separation ('=&gt;' versus ',')</h3>
<p>The perlop manpage has this to say about the '=&gt;' operator: &quot;The =&gt; operator is a synonym for the comma, but forces any word (consisting entirely of word characters) to its left to be interpreted as a string (as of 5.001). This includes words that might otherwise be considered a constant or function call.&quot;</p>
<p>Due to this stringification, the following will NOT work as you might think:</p>

<pre>  subtype StrOrArrayRef =&gt; as Str | ArrayRef;
</pre>
<p>The &quot;StrOrArrayRef&quot; type will have its stringification activated -- this causes the subtype to not be created. Since the bareword type constraints are not strings you really should not try to treat them that way. You will have to use the ',' operator instead. The authors of this package realize that all the Moose documentation and examples nearly uniformly use the '=&gt;' version of the comma operator and this could be an issue if you are converting code.</p>
<p>Patches welcome for discussion.</p> <h3>Compatibility with Sub::Exporter</h3>
<p>If you want to use Sub::Exporter with a Type Library, you need to make sure you export all the type constraints declared AS WELL AS any additional export targets. For example if you do:</p>

<pre>  package TypeAndSubExporter;
  use MooseX::Types::Moose qw(Str);
  use MooseX::Types -declare =&gt; [qw(MyStr)];
  use Sub::Exporter -setup =&gt; { exports =&gt; [qw(something)] };
  subtype MyStr, as Str;
  sub something {
      return 1;
  }
  # then in another module ...
  package Foo;
  use TypeAndSubExporter qw(MyStr);
</pre>
<p>You'll get a &quot;&quot;MyStr&quot; is not exported by the TypeAndSubExporter module&quot; error. It can be worked around by:</p>

<pre>  - use Sub::Exporter -setup =&gt; { exports =&gt; [ qw(something) ] };
  + use Sub::Exporter -setup =&gt; { exports =&gt; [ qw(something MyStr) ] };
</pre>
<p>This is a workaround and I am exploring how to make these modules work better together. I realize this workaround will lead a lot of duplication in your export declarations and will be onerous for large type libraries. Patches and detailed test cases welcome. See the tests directory for a start on this.</p> <h2>COMBINING TYPE LIBRARIES</h2>
<p>You may want to combine a set of types for your application with other type libraries, like MooseX::Types::Moose or MooseX::Types::Common::String.</p>
<p>The MooseX::Types::Combine module provides a simple API for combining a set of type libraries together.</p> <h2>SEE ALSO</h2>
<p>Moose, Moose::Util::TypeConstraints, MooseX::Types::Moose, Sub::Exporter</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many thanks to the &quot;#moose&quot; cabal on &quot;irc.perl.org&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>Robert 'phaylon' Sedlacek &lt;phaylon@cpan.org&gt;</li> <li>Rafael Kitover &lt;rkitover@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Matt S Trout &lt;mst@shadowcat.co.uk&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Mark Fowler &lt;mark@twoshortplanks.com&gt;</li> <li>Tomas Doran (t0m) &lt;bobtfish@bobtfish.net&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Paul Fenwick &lt;pjf@perltraining.com.au&gt;</li> <li>Tadeusz Sośnierz &lt;tadeusz.sosnierz@onet.pl&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
