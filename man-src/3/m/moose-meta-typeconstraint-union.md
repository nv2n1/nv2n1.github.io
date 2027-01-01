---
title: "Moose::Meta::TypeConstraint::Union(3)"
name: "moose-meta-typeconstraint-union"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint-union/"
description: "Moose::Meta::TypeConstraint::Union – A union of Moose type constraints"
---

<p>Moose::Meta::TypeConstraint::Union – A union of Moose type constraints</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This metaclass represents a union of type constraints. A union takes multiple type constraints, and is true if any one of its member constraints is true.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint::Union&quot; is a subclass of Moose::Meta::TypeConstraint.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeConstraint::Union-&gt;new(%options)</h3>
<p>This creates a new class type constraint based on the given %options.</p>
<p>It takes the same options as its parent. It also requires an additional option, &quot;type_constraints&quot;. This is an array reference containing the Moose::Meta::TypeConstraint objects that are the members of the union type. The &quot;name&quot; option defaults to the names all of these member types sorted and then joined by a pipe (|).</p>
<p>The constructor sets the implementation of the constraint so that is simply calls &quot;check&quot; on the newly created object.</p>
<p>Finally, the constructor also makes sure that the object's &quot;coercion&quot; attribute is a Moose::Meta::TypeCoercion::Union object.</p> <h3>$constraint-&gt;type_constraints</h3>
<p>This returns the array reference of &quot;type_constraints&quot; provided to the constructor.</p> <h3>$constraint-&gt;parent</h3>
<p>This returns the nearest common ancestor of all the components of the union.</p> <h3>$constraint-&gt;check($value)</h3> <h3>$constraint-&gt;validate($value)</h3>
<p>These two methods simply call the relevant method on each of the member type constraints in the union. If any type accepts the value, the value is valid.</p>
<p>With &quot;validate&quot; the error message returned includes all of the error messages returned by the member type constraints.</p> <h3>$constraint-&gt;equals($type_name_or_object)</h3>
<p>A type is considered equal if it is also a union type, and the two unions have the same member types.</p> <h3>$constraint-&gt;find_type_for($value)</h3>
<p>This returns the first member type constraint for which check($value) is true, allowing you to determine which of the Union's member type constraints a given value matches.</p> <h3>$constraint-&gt;is_a_type_of($type_name_or_object)</h3>
<p>This returns true if all of the member type constraints return true for the &quot;is_a_type_of&quot; method.</p> <h3>$constraint-&gt;is_subtype_of</h3>
<p>This returns true if all of the member type constraints return true for the &quot;is_subtype_of&quot; method.</p> <h3>$constraint-&gt;create_child_type(%options)</h3>
<p>This returns a new Moose::Meta::TypeConstraint object with the type as its parent.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
