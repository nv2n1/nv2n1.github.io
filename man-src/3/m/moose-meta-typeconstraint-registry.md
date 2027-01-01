---
title: "Moose::Meta::TypeConstraint::Registry(3)"
name: "moose-meta-typeconstraint-registry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint-registry/"
description: "Moose::Meta::TypeConstraint::Registry – registry for type constraints"
---

<p>Moose::Meta::TypeConstraint::Registry – registry for type constraints</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is a registry that maps type constraint names to Moose::Meta::TypeConstraint objects.</p>
<p>Currently, it is only used internally by Moose::Util::TypeConstraints, which creates a single global registry.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint::Registry&quot; is a subclass of Class::MOP::Object.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeConstraint::Registry-&gt;new(%options)</h3>
<p>This creates a new registry object based on the provided %options:</p>
<ul> <li>parent_registry <p>This is an optional Moose::Meta::TypeConstraint::Registry object.</p> </li> <li>type_constraints <p>This is hash reference of type names to type objects. This is optional. Constraints can be added to the registry after it is created.</p> </li>
</ul> <h3>$registry-&gt;get_parent_registry</h3>
<p>Returns the registry's parent registry, if it has one.</p> <h3>$registry-&gt;has_parent_registry</h3>
<p>Returns true if the registry has a parent.</p> <h3>$registry-&gt;set_parent_registry($registry)</h3>
<p>Sets the parent registry.</p> <h3>$registry-&gt;get_type_constraint($type_name)</h3>
<p>This returns the Moose::Meta::TypeConstraint object from the registry for the given name, if one exists.</p> <h3>$registry-&gt;has_type_constraint($type_name)</h3>
<p>Returns true if the registry has a type of the given name.</p> <h3>$registry-&gt;add_type_constraint($type)</h3>
<p>Adds a new Moose::Meta::TypeConstraint object to the registry.</p> <h3>$registry-&gt;find_type_constraint($type_name)</h3>
<p>This method looks in the current registry for the named type. If the type is not found, then this method will look in the registry's parent, if it has one.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
