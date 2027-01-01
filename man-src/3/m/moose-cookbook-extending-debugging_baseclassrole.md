---
title: "Moose::Cookbook::Extending::Debugging_BaseClassRole(3)"
name: "moose-cookbook-extending-debugging_baseclassrole"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-extending-debugging_baseclassrole/"
description: "Moose::Cookbook::Extending::Debugging_BaseClassRole – Providing a role for the base object class"
---

<p>Moose::Cookbook::Extending::Debugging_BaseClassRole – Providing a role for the base object class</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MooseX::Debugging;
  use Moose::Exporter;
  Moose::Exporter-&gt;setup_import_methods(
      base_class_roles =&gt; ['MooseX::Debugging::Role::Object'],
  );
  package MooseX::Debugging::Role::Object;
  use Moose::Role;
  sub BUILD {}
  after BUILD =&gt; sub {
      my $self = shift;
      warn "Made a new " . ( ref $self ) . " object\n";
  };</code></pre><h2>DESCRIPTION</h2>
<p>In this example, we provide a role for the base object class that adds some simple debugging output. Every time an object is created, it spits out a warning saying what type of object it was.</p>
<p>Obviously, a real debugging role would do something more interesting, but this recipe is all about how we apply that role.</p>
<p>In this case, with the combination of Moose::Exporter and Moose::Util::MetaRole, we ensure that when a module does &quot;use MooseX::Debugging&quot;, it automatically gets the debugging role applied to its base object class.</p>
<p>There are a few pieces of code worth looking at more closely.</p>

<pre>  Moose::Exporter-&gt;setup_import_methods(
      base_class_roles =&gt; ['MooseX::Debugging::Role::Object'],
  );
</pre>
<p>This creates an &quot;import&quot; method in the &quot;MooseX::Debugging&quot; package. Since we are not actually exporting anything, we do not pass &quot;setup_import_methods&quot; any parameters related to exports, but we need to have an &quot;import&quot; method to ensure that our &quot;init_meta&quot; method is called. The &quot;init_meta&quot; is created by &quot;setup_import_methods&quot; for us, since we passed the &quot;base_class_roles&quot; parameter. The generated &quot;init_meta&quot; will in turn call Moose::Util::MetaRole::apply_base_class_roles.</p>

<pre>  sub BUILD {}
  after BUILD =&gt; sub {
      ...
  };
</pre>
<p>Due to the way role composition currently works, if the class that a role is composed into contains a &quot;BUILD&quot; method, then that will override the &quot;BUILD&quot; method in any roles it composes, which is typically not what you want. Using a method modifier on &quot;BUILD&quot; avoids this issue, since method modifiers compose together rather than being overridden. Method modifiers require that a method exists in order to wrap, however, so we also provide a stub method to wrap if no &quot;BUILD&quot; method exists in the class.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
