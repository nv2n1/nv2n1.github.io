---
title: "Moose::Meta::TypeConstraint::Parameterizable(3)"
name: "moose-meta-typeconstraint-parameterizable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-typeconstraint-parameterizable/"
description: "Moose::Meta::TypeConstraint::Parameterizable – Type constraints which can take a parameter (ArrayRef)"
---

<p>Moose::Meta::TypeConstraint::Parameterizable – Type constraints which can take a parameter (ArrayRef)</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class represents a parameterizable type constraint. This is a type constraint like &quot;ArrayRef&quot; or &quot;HashRef&quot;, that can be parameterized and made more specific by specifying a contained type. For example, instead of just an &quot;ArrayRef&quot; of anything, you can specify that is an &quot;ArrayRef[Int]&quot;.</p>
<p>A parameterizable constraint should not be used as an attribute type constraint. Instead, when parameterized it creates a Moose::Meta::TypeConstraint::Parameterized which should be used.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::TypeConstraint::Parameterizable&quot; is a subclass of Moose::Meta::TypeConstraint.</p> <h2>METHODS</h2>
<p>This class is intentionally not documented because the API is confusing and needs some work.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
