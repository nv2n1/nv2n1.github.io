---
title: "Moose::Meta::Method::Destructor(3)"
name: "moose-meta-method-destructor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-method-destructor/"
description: "Moose::Meta::Method::Destructor – Method Meta Object for destructors"
---

<p>Moose::Meta::Method::Destructor – Method Meta Object for destructors</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class is a subclass of Class::MOP::Method::Inlined that provides Moose-specific functionality for inlining destructors.</p>
<p>To understand this class, you should read the Class::MOP::Method::Inlined documentation as well.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Method::Destructor&quot; is a subclass of Moose::Meta::Method <i>and</i> Class::MOP::Method::Inlined.</p> <h2>METHODS</h2> <h3>Moose::Meta::Method::Destructor-&gt;new(%options)</h3>
<p>This constructs a new object. It accepts the following options:</p>
<ul> <li>package_name <p>The package for the class in which the destructor is being inlined. This option is required.</p> </li> <li>name <p>The name of the destructor method. This option is required.</p> </li> <li>metaclass <p>The metaclass for the class this destructor belongs to. This is optional, as it can be set later by calling &quot;$metamethod-&gt;attach_to_class&quot;.</p> </li>
</ul> <h3>Moose::Meta;:Method::Destructor-&gt;is_needed($metaclass)</h3>
<p>Given a Moose::Meta::Class object, this method returns a boolean indicating whether the class needs a destructor. If the class or any of its parents defines a &quot;DEMOLISH&quot; method, it needs a destructor.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
