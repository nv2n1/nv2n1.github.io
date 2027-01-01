---
title: "Moose::Meta::TypeConstraint::DuckType(3)"
name: "moose-meta-typeconstraint-ducktype"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint-ducktype/"
description: "Moose::Meta::TypeConstraint::DuckType – Type constraint for duck typing"
---

<p>Moose::Meta::TypeConstraint::DuckType – Type constraint for duck typing</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class represents type constraints based on an enumerated list of required methods.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint::DuckType&quot; is a subclass of Moose::Meta::TypeConstraint.</p> <h2>METHODS</h2> <h3>Moose::Meta::TypeConstraint::DuckType-&gt;new(%options)</h3>
<p>This creates a new duck type constraint based on the given %options.</p>
<p>It takes the same options as its parent, with several exceptions. First, it requires an additional option, &quot;methods&quot;. This should be an array reference containing a list of required method names. Second, it automatically sets the parent to the &quot;Object&quot; type.</p>
<p>Finally, it ignores any provided &quot;constraint&quot; option. The constraint is generated automatically based on the provided &quot;methods&quot;.</p> <h3>$constraint-&gt;methods</h3>
<p>Returns the array reference of required methods provided to the constructor.</p> <h3>$constraint-&gt;create_child_type</h3>
<p>This returns a new Moose::Meta::TypeConstraint object with the type as its parent.</p>
<p>Note that it does <i>not</i> return a &quot;Moose::Meta::TypeConstraint::DuckType&quot; object!</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
