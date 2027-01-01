---
title: "Class::MOP::Method::Wrapped(3)"
name: "class-mop-method-wrapped"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method-wrapped/"
description: "Class::MOP::Method::Wrapped – Method Meta Object for methods with before/after/around modifiers"
---

<p>Class::MOP::Method::Wrapped – Method Meta Object for methods with before/after/around modifiers</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This is a Class::MOP::Method subclass which implements before, after, and around method modifiers.</p> <h2>METHODS</h2> <h3>Class::MOP::Method::Wrapped-&gt;wrap($metamethod, %options)</h3>
<p>This is the constructor. It accepts a Class::MOP::Method object and a hash of options.</p>
<p>The options are:</p>
<ul> <li>name <p>The method name (without a package name). This will be taken from the provided Class::MOP::Method object if it is not provided.</p> </li> <li>package_name <p>The package name for the method. This will be taken from the provided Class::MOP::Method object if it is not provided.</p> </li> <li>associated_metaclass <p>An optional Class::MOP::Class object. This is the metaclass for the method's class.</p> </li>
</ul> <h3>$metamethod-&gt;get_original_method</h3>
<p>This returns the Class::MOP::Method object that was passed to the constructor.</p> <h3>$metamethod-&gt;add_before_modifier($code)</h3> <h3>$metamethod-&gt;add_after_modifier($code)</h3> <h3>$metamethod-&gt;add_around_modifier($code)</h3>
<p>These methods all take a subroutine reference and apply it as a modifier to the original method.</p> <h3>$metamethod-&gt;before_modifiers</h3> <h3>$metamethod-&gt;after_modifiers</h3> <h3>$metamethod-&gt;around_modifiers</h3>
<p>These methods all return a list of subroutine references which are acting as the specified type of modifier.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
