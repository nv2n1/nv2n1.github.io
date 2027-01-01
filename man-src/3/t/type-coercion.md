---
title: "Type::Coercion(3)"
name: "type-coercion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-coercion/"
description: "Type::Coercion – a set of coercions to a particular target type constraint"
---

<p>Type::Coercion – a set of coercions to a particular target type constraint</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2> <h3>Constructors</h3>
<dl> 
<dt>new(%attributes)</dt> 
<dd>Moose-style constructor function.</dd> 
<dt>&quot;add($c1, $c2)&quot;</dt> 
<dd>Create a Type::Coercion from two existing Type::Coercion objects.</dd>
</dl> <h3>Attributes</h3>
<p>Attributes are named values that may be passed to the constructor. For each attribute, there is a corresponding reader method. For example:</p>

<pre>   my $c = Type::Coercion-&gt;new( type_constraint =&gt; Int );
   my $t = $c-&gt;type_constraint;  # Int
</pre>
<p><i>Important attributes</i></p>
<p>These are the attributes you are likely to be most interested in providing when creating your own type coercions, and most interested in reading when dealing with coercion objects.</p>
<dl> 
<dt>&quot;type_constraint&quot;</dt> 
<dd>Weak reference to the target type constraint (i.e. the type constraint which the output of coercion coderefs is expected to conform to).</dd> 
<dt>&quot;type_coercion_map&quot;</dt> 
<dd>Arrayref of source-type/code pairs.</dd> 
<dt>&quot;frozen&quot;</dt> 
<dd>Boolean; default false. A frozen coercion cannot have &quot;add_type_coercions&quot; called upon it.</dd> 
<dt>&quot;name&quot;</dt> 
<dd>A name for the coercion. These need to conform to certain naming rules (they must begin with an uppercase letter and continue using only letters, digits 0-9 and underscores). <p>Optional; if not supplied will be an anonymous coercion.</p> </dd> 
<dt>&quot;display_name&quot;</dt> 
<dd>A name to display for the coercion when stringified. These don't have to conform to any naming rules. Optional; a default name will be calculated from the &quot;name&quot;.</dd> 
<dt>&quot;library&quot;</dt> 
<dd>The package name of the type library this coercion is associated with. Optional. Informational only: setting this attribute does not install the coercion into the package.</dd>
</dl>
<p><i>Attributes related to parameterizable and parameterized coercions</i></p>
<p>The following attributes are used for parameterized coercions, but are not fully documented because they may change in the near future:</p>
<dl> 
<dt>&quot;coercion_generator&quot;</dt> 
 
<dt>&quot;parameters&quot;</dt> 
 
<dt>&quot;parameterized_from&quot;</dt> 

</dl>
<p><i>Lazy generated attributes</i></p>
<p>The following attributes should not be usually passed to the constructor; unless you're doing something especially unusual, you should rely on the default lazily-built return values.</p>
<dl> 
<dt>&quot;compiled_coercion&quot;</dt> 
<dd>Coderef to coerce a value ($_[0]). <p>The general point of this attribute is that you should not set it, but rely on the lazily-built default. Type::Coerce will usually generate a pretty fast coderef, inlining all type constraint checks, etc.</p> </dd> 
<dt>&quot;moose_coercion&quot;</dt> 
<dd>A Moose::Meta::TypeCoercion object equivalent to this one. Don't set this manually; rely on the default built one.</dd>
</dl> <h3>Methods</h3>
<p><i>Predicate methods</i></p>
<p>These methods return booleans indicating information about the coercion. They are each tightly associated with a particular attribute. (See &quot;Attributes&quot;.)</p>
<dl> 
<dt>&quot;has_type_constraint&quot;, &quot;has_library&quot;</dt> 
<dd>Simple Moose-style predicate methods indicating the presence or absence of an attribute.</dd> 
<dt>&quot;is_anon&quot;</dt> 
<dd>Returns true iff the coercion does not have a &quot;name&quot;.</dd>
</dl>
<p>The following predicates are used for parameterized coercions, but are not fully documented because they may change in the near future:</p>
<dl> 
<dt>&quot;has_coercion_generator&quot;</dt> 
 
<dt>&quot;has_parameters&quot;</dt> 
 
<dt>&quot;is_parameterizable&quot;</dt> 
 
<dt>&quot;is_parameterized&quot;</dt> 

</dl>
<p><i>Coercion</i></p>
<p>The following methods are used for coercing values to a type constraint:</p>
<dl> 
<dt>coerce($value)</dt> 
<dd>Coerce the value to the target type. <p>Returns the coerced value, or the original value if no coercion was possible.</p> </dd> 
<dt>check_coerce($value)</dt> 
<dd>Coerce the value to the target type, and checks that the coerced value passes the target type constraint. <p>Returns the coerced value if it passes the target type constraint, or undef if it does not.</p> </dd> 
<dt>assert_coerce($value)</dt> 
<dd>Coerce the value to the target type, and throw an exception if the result does not validate against the target type constraint. <p>Returns the coerced value.</p> <p>If this type coercion does not have an associated target type constraint, then will not attempt to validate against it, and will always return the coerced value, never throwing an exception (in theory).</p> </dd>
</dl>
<p><i>Coercion code definition methods</i></p>
<p>These methods all return $self so are suitable for chaining.</p>
<dl> 
<dt>&quot;add_type_coercions($type1, $code1, ...)&quot;</dt> 
<dd>Takes one or more pairs of Type::Tiny constraints and coercion code, creating an ordered list of source types and coercion codes. <p>Coercion codes can be expressed as either a string of Perl code (this includes objects which overload stringification), or a coderef (or object that overloads coderefification). In either case, the value to be coerced is $_.</p> <p>add_type_coercions($coercion_object) also works, and can be used to copy coercions from another type constraint:</p>  <pre>   $type-&gt;coercion-&gt;add_type_coercions($othertype-&gt;coercion)-&gt;freeze;
    </pre> </dd> 
<dt>&quot;freeze&quot;</dt> 
<dd>Sets the &quot;frozen&quot; attribute to true. Called automatically by Type::Tiny sometimes.</dd> 
<dt>&quot;i_really_want_to_unfreeze&quot;</dt> 
<dd>If you really want to unfreeze a coercion, call this method. <p>Don't call this method. It will potentially lead to subtle bugs.</p> <p>This method is considered unstable; future versions of Type::Tiny may alter its behaviour (e.g. to throw an exception if it has been detected that unfreezing this particular coercion will cause bugs).</p> </dd>
</dl>
<p><i>Parameterization</i></p>
<p>The following method is used for parameterized coercions, but is not fully documented because it may change in the near future:</p>
<dl> 
<dt>parameterize(@params)</dt> 

</dl>
<p><i>Type coercion introspection methods</i></p>
<p>These methods allow you to determine a coercion's relationship to type constraints:</p>
<dl> 
<dt>has_coercion_for_type($source_type)</dt> 
<dd>Returns true iff this coercion has a coercion from the source type. <p>Returns the special string &quot;0 but true&quot; if no coercion should actually be necessary for this type. (For example, if a coercion coerces to a theoretical &quot;Number&quot; type, there is probably no coercion necessary for values that already conform to the &quot;Integer&quot; type.)</p> </dd> 
<dt>has_coercion_for_value($value)</dt> 
<dd>Returns true iff the value could be coerced by this coercion. <p>Returns the special string &quot;0 but true&quot; if no coercion would be actually be necessary for this value (due to it already meeting the target type constraint).</p> </dd>
</dl>
<p>The &quot;type_constraint&quot; attribute provides a type constraint object for the target type constraint of the coercion. See &quot;Attributes&quot;.</p>
<p><i>Inlining methods</i></p>
<p>The following methods are used to generate strings of Perl code which may be pasted into stringy &quot;eval&quot;uated subs to perform type coercions:</p>
<dl> 
<dt>&quot;can_be_inlined&quot;</dt> 
<dd>Returns true iff the coercion can be inlined.</dd> 
<dt>inline_coercion($varname)</dt> 
<dd>Much like &quot;inline_coerce&quot; from Type::Tiny.</dd>
</dl>
<p><i>Other methods</i></p>
<dl> 
<dt>&quot;qualified_name&quot;</dt> 
<dd>For non-anonymous coercions that have a library, returns a qualified &quot;MyLib::MyCoercion&quot; sort of name. Otherwise, returns the same as &quot;name&quot;.</dd> 
<dt>isa($class), can($method), AUTOLOAD(@args)</dt> 
<dd>If Moose is loaded, then the combination of these methods is used to mock a Moose::Meta::TypeCoercion.</dd>
</dl>
<p>The following methods exist for Moose/Mouse compatibility, but do not do anything useful.</p>
<dl> 
<dt>&quot;compile_type_coercion&quot;</dt> 
 
<dt>&quot;meta&quot;</dt> 

</dl> <h3>Overloading</h3>
<ul> <li>Boolification is overloaded to always return true.</li> <li>Coderefification is overloaded to call &quot;coerce&quot;.</li> <li>On Perl 5.10.1 and above, smart match is overloaded to call &quot;has_coercion_for_value&quot;.</li>
</ul>
<p>Previous versions of Type::Coercion would overload the &quot;+&quot; operator to call &quot;add&quot;. Support for this was dropped after 0.040.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><i>Attempt to add coercion code to a Type::Coercion which has been frozen</i></dt> 
<dd>Type::Tiny type constraints are designed as immutable objects. Once you've created a constraint, rather than modifying it you generally create child constraints to do what you need. <p>Type::Coercion objects, on the other hand, are mutable. Coercion routines can be added at any time during the object's lifetime.</p> <p>Sometimes Type::Tiny needs to freeze a Type::Coercion object to prevent this. In Moose and Mouse code this is likely to happen as soon as you use a type constraint in an attribute.</p> <p>Workarounds:</p> </dd>
</dl> <ul> <li>Define as many of your coercions as possible within type libraries, not within the code that uses the type libraries. The type library will be evaluated relatively early, likely before there is any reason to freeze a coercion.</li> <li>If you do need to add coercions to a type within application code outside the type library, instead create a subtype and add coercions to that. The &quot;plus_coercions&quot; method provided by Type::Tiny should make this simple.</li>
</ul>  <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny::Manual.</p>
<p>Type::Tiny, Type::Library, Type::Utils, Types::Standard.</p>
<p>Type::Coercion::Union.</p>
<p>Moose::Meta::TypeCoercion.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
