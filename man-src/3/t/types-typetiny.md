---
title: "Types::TypeTiny(3)"
name: "types-typetiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-types-typetiny/"
description: "Types::TypeTiny – type constraints used internally by Type::Tiny"
---

<p>Types::TypeTiny – type constraints used internally by Type::Tiny</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p>
<p>The <b>BoolLike</b> type is currently unstable.</p> <h2>DESCRIPTION</h2>
<p>Dogfooding.</p>
<p>This isn't a real Type::Library-based type library; that would involve too much circularity. But it exports some type constraints which, while designed for use within Type::Tiny, may be more generally useful.</p> <h3>Types</h3>
<ul> <li><b>StringLike</b> <p>Accepts strings and objects overloading stringification.</p> </li> <li><b>BoolLike</b> <p>Accepts undef, &quot;&quot;, 0, 1; accepts any blessed object overloading &quot;bool&quot;; accepts any blessed object overloading &quot;0+&quot; to return 0 or 1. (Needs to actually call the overloaded operation to check that.) Also accepts any object that inherits from &quot;boolean&quot; or reports that as a role (&quot;DOES&quot;).</p> <p>Warning: an object which overloads &quot;0+&quot; without also turning on overload fallbacks may actually be useless as a practical boolean. But some common objects such as JSON::PP's booleans overload &quot;0+&quot; instead of overloading &quot;bool&quot; (thankfully with fallbacks enabled!) so we do need to support this.</p> <p>The intention of this type is to be a version of <b>Bool</b> which also accepts common boolean objects such as JSON::PP::Boolean. It is currently unstable and the exact definition of the type may change to better implement that intended functionality.</p> </li> <li><b>HashLike[`a]</b> <p>Accepts hashrefs and objects overloading hashification.</p> <p>Since Types::TypeTiny 1.012, may be parameterized with another type constraint like <b>HashLike[Int]</b>.</p> </li> <li><b>ArrayLike[`a]</b> <p>Accepts arrayrefs and objects overloading arrayfication.</p> <p>Since Types::TypeTiny 1.012, may be parameterized with another type constraint like <b>ArrayLike[Int]</b>.</p> </li> <li><b>CodeLike</b> <p>Accepts coderefs and objects overloading codification.</p> </li> <li><b>TypeTiny</b> <p>Accepts blessed Type::Tiny objects.</p> </li> <li><b>_ForeignTypeConstraint</b> <p>Any reference which to_TypeTiny recognizes as something that can be coerced to a Type::Tiny object.</p> <p>Yes, the underscore is included.</p> </li>
</ul> <h3>Coercion Functions</h3>
<dl> 
<dt>to_TypeTiny($constraint)</dt> 
<dd>Promotes (or &quot;demotes&quot; if you prefer) a &quot;foreign&quot; type constraint to a Type::Tiny object. Can handle:</dd>
</dl> <ul> <li>Moose types (including Moose::Meta::TypeConstraint objects and MooseX::Types::TypeDecorator objects).</li> <li>Mouse types (including Mouse::Meta::TypeConstraint objects).</li> <li>Validation::Class and Validation::Class::Simple objects.</li> <li>Types built using Type::Library::Compiler.</li> <li>Any object which provides &quot;check&quot; and &quot;get_message&quot; methods. (This includes Specio and Type::Nano types.) If the object provides &quot;has_coercion&quot; and coerce methods, these will be used to handle quoting. If the object provides &quot;can_be_inlined&quot; and &quot;inline_check&quot; methods, these will be used to handling inlining. If the object provides a &quot;name&quot; method, this will be assumed to return the type name.</li> <li>Coderefs (but not blessed coderefs or objects overloading &quot;&amp;{}&quot; unless they provide the methods described above!) Coderefs are expected to return true iff $_ passes the constraint. If $_ fails the type constraint, they may either return false, or die with a helpful error message.</li> <li>Sub::Quote-enabled coderefs. These are handled the same way as above, but Type::Tiny will consult Sub::Quote to determine if they can be inlined.</li>
</ul>  <h3>Methods</h3>
<p>These are implemented so that &quot;Types::TypeTiny-&gt;meta-&gt;get_type($foo)&quot; works, for rough compatibility with a real Type::Library type library.</p>
<dl> 
<dt>&quot;meta&quot;</dt> 
 
<dt>&quot;type_names&quot;</dt> 
 
<dt>get_type($name)</dt> 
 
<dt>has_type($name)</dt> 
 
<dt>&quot;coercion_names&quot;</dt> 
 
<dt>get_coercion($name)</dt> 
 
<dt>has_coercion($name)</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
