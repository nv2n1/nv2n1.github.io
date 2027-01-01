---
title: "Type::Registry(3)"
name: "type-registry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-registry/"
description: "Type::Registry – a glorified hashref for looking up type constraints"
---

<p>Type::Registry – a glorified hashref for looking up type constraints</p> <h2>SYNOPSIS</h2>
<pre><code>   package Foo::Bar;
   
   use Type::Registry;
   
   my $reg = "Type::Registry"-&gt;for_me;  # a registry for Foo::Bar
   
   # Register all types from Types::Standard
   $reg-&gt;add_types(-Standard);
   
   # Register just one type from Types::XSD
   $reg-&gt;add_types(-XSD =&gt; ["NonNegativeInteger"]);
   
   # Register all types from MyApp::Types
   $reg-&gt;add_types("MyApp::Types");
   
   # Create a type alias
   $reg-&gt;alias_type("NonNegativeInteger" =&gt; "Count");
   
   # Look up a type constraint
   my $type = $reg-&gt;lookup("ArrayRef[Count]");
   
   $type-&gt;check([1, 2, 3.14159]);  # croaks</code></pre><p>Alternatively:</p><pre><code>   package Foo::Bar;
   
   use Type::Registry qw( t );
   
   # Register all types from Types::Standard
   t-&gt;add_types(-Standard);
   
   # Register just one type from Types::XSD
   t-&gt;add_types(-XSD =&gt; ["NonNegativeInteger"]);
   
   # Register all types from MyApp::Types
   t-&gt;add_types("MyApp::Types");
   
   # Create a type alias
   t-&gt;alias_type("NonNegativeInteger" =&gt; "Count");
   
   # Look up a type constraint
   my $type = t("ArrayRef[Count]");
   
   $type-&gt;check([1, 2, 3.14159]);  # croaks</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>A type registry is basically just a hashref mapping type names to type constraint objects.</p> <h3>Constructors</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Create a new glorified hashref.</dd> 
<dt>for_class($class)</dt> 
<dd>Create or return the existing glorified hashref associated with the given class. <p>Note that any type constraint you have imported from Type::Library-based type libraries will be automatically available in your class' registry.</p> </dd> 
<dt>&quot;for_me&quot;</dt> 
<dd>Create or return the existing glorified hashref associated with the caller.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>add_types(@libraries)</dt> 
<dd>The libraries list is treated as an &quot;optlist&quot; (a la Data::OptList). <p>Strings are the names of type libraries; if the first character is a hyphen, it is expanded to the &quot;Types::&quot; prefix. If followed by an arrayref, this is the list of types to import from that library. Otherwise, imports all types from the library.</p>  <pre>   use Type::Registry qw(t);
   
   t-&gt;add_types(-Standard);  # OR: t-&gt;add_types(&quot;Types::Standard&quot;);
   
   t-&gt;add_types(
      -TypeTiny =&gt; ['HashLike'],
      -Standard =&gt; ['HashRef' =&gt; { -as =&gt; 'RealHash' }],
   );
    </pre> <p>MooseX::Types (and experimentally, MouseX::Types) libraries can also be added this way, but <i>cannot be followed by an arrayref of</i> <i>types to import</i>.</p> </dd> 
<dt>&quot;add_type($type, $name)&quot;</dt> 
<dd>The long-awaited singular form of &quot;add_types&quot;. Given a type constraint object, adds it to the registry with a given name. The name may be omitted, in which case &quot;$type-&gt;name&quot; is called, and Type::Registry will throw an error if $type is anonymous. If a name is explicitly given, Type::Registry cares not one wit whether the type constraint is anonymous. <p>This method can even add MooseX::Types and MouseX::Types type constraints; indeed anything that can be handled by Types::TypeTiny's &quot;to_TypeTiny&quot; function. (Bear in mind that to_TypeTiny <i>always</i> results in an anonymous type constraint, so $name will be required.)</p> </dd> 
<dt>&quot;alias_type($oldname, $newname)&quot;</dt> 
<dd>Create an alias for an existing type.</dd> 
<dt>simple_lookup($name)</dt> 
<dd>Look up a type in the registry by name. <p>Returns undef if not found.</p> </dd> 
<dt>foreign_lookup($name)</dt> 
<dd>Like &quot;simple_lookup&quot;, but if the type name contains &quot;::&quot;, will attempt to load it from a type library. (And will attempt to load that module.)</dd> 
<dt>lookup($name)</dt> 
<dd>Look up by name, with a DSL.  <pre>   t-&gt;lookup(&quot;Int|ArrayRef[Int]&quot;)
    </pre> <p>The DSL can be summed up as:</p>  <pre>   X               type from this registry
   My::Lib::X      type from a type library
   ~X              complementary type
   X | Y           union
   X &amp; Y           intersection
   X[...]          parameterized type
   slurpy X        slurpy type
   Foo::Bar::      class type
    </pre> <p>Croaks if not found.</p> </dd> 
<dt>make_union(@constraints), make_intersection(@constraints), make_class_type($class), make_role_type($role)</dt> 
<dd>Convenience methods for creating certain common type constraints.</dd> 
<dt>&quot;AUTOLOAD&quot;</dt> 
<dd>Overloaded to call &quot;lookup&quot;.  <pre>   $registry-&gt;Str;  # like $registry-&gt;lookup(&quot;Str&quot;)
    </pre> </dd> 
<dt>&quot;get_parent&quot;, set_parent($reg), &quot;clear_parent&quot;, &quot;has_parent&quot;</dt> 
<dd>Advanced stuff. Allows a registry to have a &quot;parent&quot; registry which it inherits type constraints from.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;t&quot;</dt> 
<dd>This class can export a function &quot;t&quot; which acts like &quot;&quot;Type::Registry&quot;-&gt;for_class($importing_class)&quot;.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Library.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
