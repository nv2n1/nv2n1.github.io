---
title: "Moose::Cookbook::Extending::Mooseish_MooseSugar(3)"
name: "moose-cookbook-extending-mooseish_moosesugar"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-extending-mooseish_moosesugar/"
description: "Moose::Cookbook::Extending::Mooseish_MooseSugar – Acting like Moose.pm and providing sugar Moose-style"
---

<p>Moose::Cookbook::Extending::Mooseish_MooseSugar – Acting like Moose.pm and providing sugar Moose-style</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Mooseish;
  use Moose::Exporter;
  Moose::Exporter-&gt;setup_import_methods(
      with_meta       =&gt; ['has_table'],
      class_metaroles =&gt; {
          class =&gt; ['MyApp::Meta::Class::Trait::HasTable'],
      },
  );
  sub has_table {
      my $meta = shift;
      $meta-&gt;table(shift);
  }
  package MyApp::Meta::Class::Trait::HasTable;
  use Moose::Role;
  has table =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'Str',
  );</code></pre><h2>DESCRIPTION</h2>
<p>This recipe expands on the use of Moose::Exporter we saw in Moose::Cookbook::Extending::ExtensionOverview and the class metaclass trait we saw in Moose::Cookbook::Meta::Table_MetaclassTrait. In this example we provide our own metaclass trait, and we also export a &quot;has_table&quot; sugar function.</p>
<p>The &quot;with_meta&quot; parameter specifies a list of functions that should be wrapped before exporting. The wrapper simply ensures that the importing package's appropriate metaclass object is the first argument to the function, so we can do &quot;my $meta = shift;&quot;.</p>
<p>See the Moose::Exporter docs for more details on its API.</p> <h2>USING MyApp::Mooseish</h2>
<p>The purpose of all this code is to provide a Moose-like interface. Here's what it would look like in actual use:</p>

<pre>  package MyApp::User;
  use namespace::autoclean;
  use Moose;
  use MyApp::Mooseish;
  has_table 'User';
  has 'username' =&gt; ( is =&gt; 'ro' );
  has 'password' =&gt; ( is =&gt; 'ro' );
  sub login { ... }
</pre> <h2>CONCLUSION</h2>
<p>Providing sugar functions can make your extension look much more Moose-ish. See Fey::ORM for a more extensive example.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
