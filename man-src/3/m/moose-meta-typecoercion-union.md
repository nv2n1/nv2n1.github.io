---
title: "Moose::Meta::TypeCoercion::Union(3)"
name: "moose-meta-typecoercion-union"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typecoercion-union/"
description: "Moose::Meta::TypeCoercion::Union – The Moose Type Coercion metaclass for Unions"
---

<p>Moose::Meta::TypeCoercion::Union – The Moose Type Coercion metaclass for Unions</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of Moose::Meta::TypeCoercion that is used for Moose::Meta::TypeConstraint::Union objects.</p> <h2>METHODS</h2> <h3>$coercion-&gt;has_coercion_for_type</h3>
<p>This method always returns false.</p> <h3>$coercion-&gt;add_type_coercions</h3>
<p>This method always throws an error. You cannot add coercions to a union type coercion.</p> <h3>$coercion-&gt;coerce($value)</h3>
<p>This method will coerce by trying the coercions for each type in the union.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
