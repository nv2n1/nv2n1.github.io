---
title: "Moose::Meta::Method::Augmented(3)"
name: "moose-meta-method-augmented"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-method-augmented/"
description: "Moose::Meta::Method::Augmented – A Moose Method metaclass for augmented methods"
---

<p>Moose::Meta::Method::Augmented – A Moose Method metaclass for augmented methods</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This class implements method augmentation logic for the Moose &quot;augment&quot; keyword.</p>
<p>The augmentation subroutine reference will be invoked explicitly using the &quot;inner&quot; keyword from the parent class's method definition.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Method::Augmented&quot; is a subclass of Moose::Meta::Method.</p> <h2>METHODS</h2> <h3>Moose::Meta::Method::Augmented-&gt;new(%options)</h3>
<p>This constructs a new object. It accepts the following options:</p>
<ul> <li>class <p>The metaclass object for the class in which the augmentation is being declared. This option is required.</p> </li> <li>name <p>The name of the method which we are augmenting. This method must exist in one of the class's superclasses. This option is required.</p> </li> <li>method <p>The subroutine reference which implements the augmentation. This option is required.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
