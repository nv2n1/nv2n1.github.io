---
title: "Moose::Meta::Instance(3)"
name: "moose-meta-instance"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-instance/"
description: "Moose::Meta::Instance – The Moose Instance metaclass"
---

<p>Moose::Meta::Instance – The Moose Instance metaclass</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>    # nothing to see here</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the low level data storage abstractions for attributes.</p>
<p>Using this API directly in your own code violates encapsulation, and we recommend that you use the appropriate APIs in Moose::Meta::Class and Moose::Meta::Attribute instead. Those APIs in turn call the methods in this class as appropriate.</p>
<p>At present, this is an empty subclass of Class::MOP::Instance, so you should see that class for all API details.</p> <h2>INHERITANCE</h2>
<p>&quot;Moose::Meta::Instance&quot; is a subclass of Class::MOP::Instance.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
