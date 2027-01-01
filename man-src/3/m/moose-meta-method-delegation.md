---
title: "Moose::Meta::Method::Delegation(3)"
name: "moose-meta-method-delegation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-method-delegation/"
description: "Moose::Meta::Method::Delegation – A Moose Method metaclass for delegation methods"
---

<p>Moose::Meta::Method::Delegation – A Moose Method metaclass for delegation methods</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of Moose::Meta::Method for delegation methods.</p> <h2>METHODS</h2> <h3>Moose::Meta::Method::Delegation-&gt;new(%options)</h3>
<p>This creates the delegation methods based on the provided %options.</p>
<dl> 
<dt><i>attribute</i></dt> 
<dd>This must be an instance of &quot;Moose::Meta::Attribute&quot; which this accessor is being generated for. This options is <b>required</b>.</dd> 
<dt><i>delegate_to_method</i></dt> 
<dd>The method in the associated attribute's value to which we delegate. This can be either a method name or a code reference.</dd> 
<dt><i>curried_arguments</i></dt> 
<dd>An array reference of arguments that will be prepended to the argument list for any call to the delegating method.</dd>
</dl> <h3>$metamethod-&gt;associated_attribute</h3>
<p>Returns the attribute associated with this method.</p> <h3>$metamethod-&gt;curried_arguments</h3>
<p>Return any curried arguments that will be passed to the delegated method.</p> <h3>$metamethod-&gt;delegate_to_method</h3>
<p>Returns the method to which this method delegates, as passed to the constructor.</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
