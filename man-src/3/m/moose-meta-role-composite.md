---
title: "Moose::Meta::Role::Composite(3)"
name: "moose-meta-role-composite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-role-composite/"
description: "Moose::Meta::Role::Composite – An object to represent the set of roles"
---

<p>Moose::Meta::Role::Composite – An object to represent the set of roles</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>A composite is a role that consists of a set of two or more roles.</p>
<p>The API of a composite role is almost identical to that of a regular role.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Role::Composite&quot; is a subclass of Moose::Meta::Role.</p> <h2>METHODS</h2> <h3>Moose::Meta::Role::Composite-&gt;new(%options)</h3>
<p>This returns a new composite role object. It accepts the same options as its parent class, with a few changes:</p>
<ul> <li>roles <p>This option is an array reference containing a list of Moose::Meta::Role object. This is a required option.</p> </li> <li>name <p>If a name is not given, one is generated from the roles provided.</p> </li> <li>apply_params(\%role_params) <p>Creates a new RoleSummation role application with %role_params and applies the composite role to it. The RoleSummation role application class used is determined by the composite role's &quot;application_role_summation_class&quot; attribute.</p> </li> <li>reinitialize($metaclass) <p>Like &quot;Class::MOP::Package-&gt;reinitialize&quot;, but doesn't allow passing a string with the package name, as there is no real package for composite roles.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
