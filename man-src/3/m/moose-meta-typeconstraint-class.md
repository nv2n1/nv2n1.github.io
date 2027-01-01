---
title: "Moose::Meta::TypeConstraint::Class(3)"
name: "moose-meta-typeconstraint-class"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint-class/"
description: "Moose::Meta::TypeConstraint::Class – Class/TypeConstraint parallel hierarchy"
---

<p>Moose::Meta::TypeConstraint::Class – Class/TypeConstraint parallel hierarchy</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class represents type constraints for a class.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint::Class&quot; is a subclass of Moose::Meta::TypeConstraint.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeConstraint::Class-&gt;new(%options)</h3>
<p>This creates a new class type constraint based on the given %options.</p>
<p>It takes the same options as its parent, with two exceptions. First, it requires an additional option, &quot;class&quot;, which is name of the constraint's class. Second, it automatically sets the parent to the &quot;Object&quot; type.</p>
<p>The constructor also overrides the hand optimized type constraint with one it creates internally.</p> <h3>$constraint-&gt;class</h3>
<p>Returns the class name associated with the constraint.</p> <h3>$constraint-&gt;parents</h3>
<p>Returns all the type's parent types, corresponding to its parent classes.</p> <h3>$constraint-&gt;is_subtype_of($type_name_or_object)</h3>
<p>If the given type is also a class type, then this checks that the type's class is a subclass of the other type's class.</p>
<p>Otherwise it falls back to the implementation in Moose::Meta::TypeConstraint.</p> <h3>$constraint-&gt;create_child_type(%options)</h3>
<p>This returns a new Moose::Meta::TypeConstraint object with the type as its parent.</p>
<p>Note that it does <i>not</i> return a &quot;Moose::Meta::TypeConstraint::Class&quot; object!</p> <h3>$constraint-&gt;get_message($value)</h3>
<p>This is the same as &quot;get_message&quot; in Moose::Meta::TypeConstraint except that it explicitly says &quot;isa&quot; was checked. This is to help users deal with accidentally autovivified type constraints.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
