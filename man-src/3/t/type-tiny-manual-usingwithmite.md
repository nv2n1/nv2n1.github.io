---
title: "Type::Tiny::Manual::UsingWithMite(3)"
name: "type-tiny-manual-usingwithmite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-usingwithmite/"
description: "Type::Tiny::Manual::UsingWithMite – how to use Type::Tiny with Mite"
---

<p>Type::Tiny::Manual::UsingWithMite – how to use Type::Tiny with Mite</p> <h2>MANUAL</h2>
<p>Mite takes an unorthodox approach to object-oriented code. When you first start a project with Mite (which we'll assume is called Your::Project), Mite will create a module called Your::Project::Mite for you.</p>
<p>Then all your classes use code like:</p>

<pre>   package Your::Project::Widget;
   
   use Your::Project::Mite -all;
   
   has name =&gt; (
      is =&gt; ro,
      isa =&gt; 'Str',
   );
   
   has id =&gt; (
      is =&gt; ro,
      isa =&gt; 'PositiveInt',
   );
   
   signature_for warble =&gt; (
      named =&gt; [
         foo   =&gt; 'Int',
         bar   =&gt; 'ArrayRef',
      ],
   );
   
   sub warble {
      my ( $self, $arg ) = @_;
      printf( &quot;%s: %d\n&quot;, $self-&gt;name, $arg-&gt;foo );
      return;
   }
   
   1;
</pre>
<p>After writing or editing each class or role, you run the command &quot;mite compile&quot; and Mite will output a collection of compiled Perl classes which have no non-core dependencies (on Perl 5.14+. There are a couple of non-core dependencies on older versions of Perl.)</p>
<p>Attribute &quot;isa&quot; options are Type::Tiny type constraints expressed as strings. Mite looks them up during compilation using &quot;dwim_type&quot; from Type::Utils, and pre-loads Types::Standard, Types::Common::String, and Types::Common::Numeric for you.</p>
<p>The &quot;signature_for&quot; keyword is similar to the corresponding function in Type::Params. Again, note that types are expressed as strings and looked up using &quot;dwim_type&quot;.</p>
<p>Any types which are inlineable should work. If using coercion, any coercions which are inlineable should work.</p> <h3>Custom Types in Mite</h3>
<p>You can define your own type library (say, Your::Project::Types) using Type::Library as normal:</p>

<pre>   package Your::Project::Types;
   
   use Type::Library
      -extends =&gt; [ 'Types::Standard', 'Types::Common::Numeric' ];
   
   __PACKAGE__-&gt;add_type(
      name    =&gt; 'Widget',
      parent  =&gt; InstanceOf['Your::Project::Widget'],
   )-&gt;coercion-&gt;add_type_coercions(
      HashRef, q{Your::Project::Widget-&gt;new($_)},
   );
   
   __PACKAGE__-&gt;make_immutable;
   
   1;
</pre>
<p>Now if your classes load Your::Project::Types they'll suddenly have a dependency on Type::Library, so you don't get that nice zero-dependency feeling. But you can add this to your &quot;.mite/config&quot; file:</p>

<pre>   types: Your::Project::Types
</pre>
<p>Now Mite will know to load that type library at compile time, and will make those types available as stringy types everywhere.</p> <h3>Compiled Type Libraries</h3>
<p>It does look really pretty to not have to quote your type constraints:</p>

<pre>   has name =&gt; (
      is   =&gt; ro,
      isa  =&gt; Str,
   );
</pre>
<p>One solution for that is Type::Library::Compiler.</p>
<p>Say you've created the custom type library above, you can use Type::Library::Compiler to compile it into a module called Your::Project::Types::Compiled, which just uses Exporter and doesn't rely on Type::Library or any other part of Type::Tiny.</p>
<p>Then your Widget class can use that:</p>

<pre>   package Your::Project::Widget;
   
   use Your::Project::Mite -all;
   use Your::Project::Types::Compiled -types;
   
   has name =&gt; (
      is   =&gt; ro,
      isa  =&gt; Str,
   );
   
   has id =&gt; (
      is   =&gt; ro,
      isa  =&gt; PositiveInt,
   );
   
   signature_for warble =&gt; (
      named =&gt; [
         foo   =&gt; Int,
         bar   =&gt; ArrayRef,
      ],
   );
   
   sub warble {
      my ( $self, $arg ) = @_;
      printf( &quot;%s: %d\n&quot;, $self-&gt;name, $arg-&gt;foo );
      return;
   }
   
   1;
</pre>
<p>The compiled type libraries are more limited than real type libraries. You can't, for example, do parameterized types with them. However, they still offer some cool features like:</p>

<pre>   Foo-&gt;check( $value )     # a few basic methods like this
   is_Foo( $value )         # boolean checks
   assert_Foo( $value )     # assertions which die
   Foo | Bar                # unions!
</pre>
<p>This way you can write a project with object orientation, roles, method modifiers, type-checked attributes, type-checked signatures, and even coercion, with no non-core dependencies! (The tools like Mite and Type::Library::Compiler are only needed by the developer, not the end user.)</p> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::UsingWithClassTiny <p>Including how to Type::Tiny in your object's &quot;BUILD&quot; method, and third-party shims between Type::Tiny and Class::Tiny.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2022-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
