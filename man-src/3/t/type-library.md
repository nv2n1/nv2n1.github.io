---
title: "Type::Library(3)"
name: "type-library"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-library/"
description: "Type::Library – tiny, yet Moo(se)-compatible type libraries"
---

<p>Type::Library – tiny, yet Moo(se)-compatible type libraries</p> <h2>SYNOPSIS</h2>
<pre><code>   package Types::Mine {
      use Scalar::Util qw(looks_like_number);
      use Type::Library -base;
      use Type::Tiny;
      
      my $NUM = "Type::Tiny"-&gt;new(
         name       =&gt; "Number",
         constraint =&gt; sub { looks_like_number($_) },
         message    =&gt; sub { "$_ ain't a number" },
      );
      
      __PACKAGE__-&gt;meta-&gt;add_type($NUM);
      
      __PACKAGE__-&gt;meta-&gt;make_immutable;
   }
      
   package Ermintrude {
      use Moo;
      use Types::Mine qw(Number);
      has favourite_number =&gt; (is =&gt; "ro", isa =&gt; Number);
   }
   
   package Bullwinkle {
      use Moose;
      use Types::Mine qw(Number);
      has favourite_number =&gt; (is =&gt; "ro", isa =&gt; Number);
   }
   
   package Maisy {
      use Mouse;
      use Types::Mine qw(Number);
      has favourite_number =&gt; (is =&gt; "ro", isa =&gt; Number);
   }</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Type::Library is a tiny class for creating MooseX::Types-like type libraries which are compatible with Moo, Moose and Mouse.</p>
<p>If you're reading this because you want to create a type library, then you're probably better off reading Type::Tiny::Manual::Libraries.</p> <h3>Type library methods</h3>
<p>A type library is a singleton class. Use the &quot;meta&quot; method to get a blessed object which other methods can get called on. For example:</p>

<pre>   Types::Mine-&gt;meta-&gt;add_type($foo);
</pre>
<dl> 
<dt>add_type($type) or add_type(%opts)</dt> 
<dd>Add a type to the library. If %opts is given, then this method calls &quot;Type::Tiny-&gt;new(%opts)&quot; first, and adds the resultant type. <p>Adding a type named &quot;Foo&quot; to the library will automatically define four functions in the library's namespace:</p> </dd>
</dl> <dl> 
<dt>&quot;Foo&quot;</dt> 
<dd>Returns the Type::Tiny object.</dd> 
<dt>is_Foo($value)</dt> 
<dd>Returns true iff $value passes the type constraint.</dd> 
<dt>assert_Foo($value)</dt> 
<dd>Returns $value iff $value passes the type constraint. Dies otherwise.</dd> 
<dt>to_Foo($value)</dt> 
<dd>Coerces the value to the type.</dd>
</dl> 
<dl> 
<dt>get_type($name)</dt> 
<dd>Gets the &quot;Type::Tiny&quot; object corresponding to the name.</dd> 
<dt>has_type($name)</dt> 
<dd>Boolean; returns true if the type exists in the library.</dd> 
<dt>&quot;type_names&quot;</dt> 
<dd>List all types defined by the library.</dd> 
<dt>add_coercion($c) or add_coercion(%opts)</dt> 
<dd>Add a standalone coercion to the library. If %opts is given, then this method calls &quot;Type::Coercion-&gt;new(%opts)&quot; first, and adds the resultant coercion. <p>Adding a coercion named &quot;FooFromBar&quot; to the library will automatically define a function in the library's namespace:</p> </dd>
</dl> <dl> 
<dt>&quot;FooFromBar&quot;</dt> 
<dd>Returns the Type::Coercion object.</dd>
</dl> 
<dl> 
<dt>get_coercion($name)</dt> 
<dd>Gets the &quot;Type::Coercion&quot; object corresponding to the name.</dd> 
<dt>has_coercion($name)</dt> 
<dd>Boolean; returns true if the coercion exists in the library.</dd> 
<dt>&quot;coercion_names&quot;</dt> 
<dd>List all standalone coercions defined by the library.</dd> 
<dt>import(@args)</dt> 
<dd>Type::Library-based libraries are exporters.</dd> 
<dt>&quot;make_immutable&quot;</dt> 
<dd>Prevents new type constraints and coercions from being added to the library, and also calls &quot;$type-&gt;coercion-&gt;freeze&quot; on every type constraint in the library. <p>(Prior to Type::Library v2, &quot;make_immutable&quot; would call &quot;$type-&gt;coercion-&gt;freeze&quot; on every constraint in the library, but not prevent new type constraints and coercions from being added to the library.)</p> </dd>
</dl> <h3>Type library exported functions</h3>
<p>Type libraries are exporters. For the purposes of the following examples, assume that the &quot;Types::Mine&quot; library defines types &quot;Number&quot; and &quot;String&quot;.</p>

<pre>   # Exports nothing.
   # 
   use Types::Mine;
   
   # Exports a function &quot;String&quot; which is a constant returning
   # the String type constraint.
   #
   use Types::Mine qw( String );
   
   # Exports both String and Number as above.
   #
   use Types::Mine qw( String Number );
   
   # Same.
   #
   use Types::Mine qw( :types );
   
   # Exports &quot;coerce_String&quot; and &quot;coerce_Number&quot;, as well as any other
   # coercions
   #
   use Types::Mine qw( :coercions );
   
   # Exports a sub &quot;is_String&quot; so that &quot;is_String($foo)&quot; is equivalent
   # to &quot;String-&gt;check($foo)&quot;.
   #
   use Types::Mine qw( is_String );
   
   # Exports &quot;is_String&quot; and &quot;is_Number&quot;.
   #
   use Types::Mine qw( :is );
   
   # Exports a sub &quot;assert_String&quot; so that &quot;assert_String($foo)&quot; is
   # equivalent to &quot;String-&gt;assert_return($foo)&quot;.
   #
   use Types::Mine qw( assert_String );
   
   # Exports &quot;assert_String&quot; and &quot;assert_Number&quot;.
   #
   use Types::Mine qw( :assert );
   
   # Exports a sub &quot;to_String&quot; so that &quot;to_String($foo)&quot; is equivalent
   # to &quot;String-&gt;coerce($foo)&quot;.
   #
   use Types::Mine qw( to_String );
   
   # Exports &quot;to_String&quot; and &quot;to_Number&quot;.
   #
   use Types::Mine qw( :to );
   
   # Exports &quot;String&quot;, &quot;is_String&quot;, &quot;assert_String&quot; and &quot;coerce_String&quot;.
   #
   use Types::Mine qw( +String );
   
   # Exports everything.
   #
   use Types::Mine qw( :all );
</pre>
<p>Type libraries automatically inherit from Exporter::Tiny; see the documentation of that module for tips and tricks importing from libraries.</p> <h3>Type::Library's methods</h3>
<p>The above sections describe the characteristics of libraries built with Type::Library. The following methods are available on Type::Library itself.</p>
<dl> 
<dt>&quot;setup_type_library( $package, $utils, \@extends )&quot;</dt> 
<dd>Sets up a package to be a type library. $utils is a boolean indicating whether to import Type::Utils into the package. @extends is a list of existing type libraries the package should extend.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny, Type::Utils, Types::Standard, Type::Coercion.</p>
<p>Moose::Util::TypeConstraints, Mouse::Util::TypeConstraints.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
