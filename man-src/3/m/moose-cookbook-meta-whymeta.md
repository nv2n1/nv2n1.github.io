---
title: "Moose::Cookbook::Meta::WhyMeta(3)"
name: "moose-cookbook-meta-whymeta"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-meta-whymeta/"
description: "Moose::Cookbook::Meta::WhyMeta – Welcome to the meta world (Why Go Meta?)"
---

<p>Moose::Cookbook::Meta::WhyMeta – Welcome to the meta world (Why Go Meta?)</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SUMMARY</h2>
<p>You might want to read Moose::Manual::MOP if you haven't done so yet.</p>
<p>If you've ever thought &quot;Moose is great, but I wish it did X differently&quot;, then you've gone meta. The meta recipes demonstrate how to change and extend the way Moose works by extending and overriding how the meta classes (Moose::Meta::Class, Moose::Meta::Attribute, etc) work.</p>
<p>The metaclass API is a set of classes that describe classes, roles, attributes, etc. The metaclass API lets you ask questions about a class, like &quot;what attributes does it have?&quot;, or &quot;what roles does the class do?&quot;</p>
<p>The metaclass system also lets you make changes to a class, for example by adding new methods or attributes.</p>
<p>The interface presented by Moose.pm (&quot;has&quot;, &quot;with&quot;, &quot;extends&quot;) is just a thin layer of syntactic sugar over the underlying metaclass system.</p>
<p>By extending and changing how this metaclass system works, you can create your own Moose variant.</p> <h3>Examples</h3>
<p>Let's say that you want to add additional properties to attributes. Specifically, we want to add a &quot;label&quot; property to each attribute, so we can write &quot;My::Class-&gt;meta()-&gt;get_attribute('size')-&gt;label()&quot;. The first recipe shows how to do this using an attribute trait.</p>
<p>You might also want to add additional properties to your metaclass. For example, if you were writing an ORM based on Moose, you could associate a table name with each class via the class's metaclass object, letting you write &quot;My::Class-&gt;meta()-&gt;table_name()&quot;.</p> <h2>SEE ALSO</h2>
<p>Many of the MooseX modules on CPAN implement metaclass extensions. A couple good examples include MooseX::Aliases and MooseX::UndefTolerant. For a more complex example see Fey::ORM or Bread::Board::Declare.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
