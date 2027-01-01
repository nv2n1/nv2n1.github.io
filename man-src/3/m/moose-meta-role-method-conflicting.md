---
title: "Moose::Meta::Role::Method::Conflicting(3)"
name: "moose-meta-role-method-conflicting"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-role-method-conflicting/"
description: "Moose::Meta::Role::Method::Conflicting – A Moose metaclass for conflicting methods in Roles"
---

<p>Moose::Meta::Role::Method::Conflicting – A Moose metaclass for conflicting methods in Roles</p> <h2>VERSION</h2>
<p>version 2.4000</p>  <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Role::Method::Conflicting&quot; is a subclass of Moose::Meta::Role::Method::Required.</p> <h2>METHODS</h2> <h3>Moose::Meta::Role::Method::Conflicting-&gt;new(%options)</h3>
<p>This creates a new type constraint based on the provided %options:</p>
<ul> <li>name <p>The method name. This is required.</p> </li> <li>roles <p>The list of role names that generated the conflict. This is required.</p> </li>
</ul> <h3>$method-&gt;name</h3>
<p>Returns the conflicting method's name, as provided to the constructor.</p> <h3>$method-&gt;roles</h3>
<p>Returns the roles that generated this conflicting method, as provided to the constructor.</p> <h3>$method-&gt;roles_as_english_list</h3>
<p>Returns the roles that generated this conflicting method as an English list.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
