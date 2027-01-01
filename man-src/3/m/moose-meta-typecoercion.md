---
title: "Moose::Meta::TypeCoercion(3)"
name: "moose-meta-typecoercion"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typecoercion/"
description: "Moose::Meta::TypeCoercion – The Moose Type Coercion metaclass"
---

<p>Moose::Meta::TypeCoercion – The Moose Type Coercion metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>A type coercion object is basically a mapping of one or more type constraints and the associated coercions subroutines.</p>
<p>It's unlikely that you will need to instantiate an object of this class directly, as it's part of the deep internals of Moose.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeCoercion-&gt;new(%options)</h3>
<p>Creates a new type coercion object, based on the options provided.</p>
<dl> 
<dt>•</dt> 
<dd>type_constraint <p>This is the Moose::Meta::TypeConstraint object for the type that is being coerced <i>to</i>.</p> </dd>
</dl> <h3>$coercion-&gt;type_coercion_map</h3>
<p>This returns the map of type constraints to coercions as an array reference. The values of the array alternate between type names and subroutine references which implement the coercion.</p>
<p>The value is an array reference because coercions are tried in the order they are added.</p> <h3>$coercion-&gt;type_constraint</h3>
<p>This returns the Moose::Meta::TypeConstraint that was passed to the constructor.</p> <h3>$coercion-&gt;has_coercion_for_type($type_name)</h3>
<p>Returns true if the coercion can coerce the named type.</p> <h3>$coercion-&gt;add_type_coercions( $type_name =&gt; $sub, ... )</h3>
<p>This method takes a list of type names and subroutine references. If the coercion already has a mapping for a given type, it throws an exception.</p>
<p>Coercions are actually</p> <h3>$coercion-&gt;coerce($value)</h3>
<p>This method takes a value and applies the first valid coercion it finds.</p>
<p>This means that if the value could belong to more than type in the coercion object, the first coercion added is used.</p> <h3>Moose::Meta::TypeCoercion-&gt;meta</h3>
<p>This will return a Class::MOP::Class instance for this class.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
