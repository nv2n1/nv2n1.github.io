---
title: "MooseX::NonMoose::Meta::Role::Constructor(3)"
name: "moosex-nonmoose-meta-role-constructor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-nonmoose-meta-role-constructor/"
description: "MooseX::NonMoose::Meta::Role::Constructor – constructor method trait for MooseX::NonMoose"
---

<p>MooseX::NonMoose::Meta::Role::Constructor – constructor method trait for MooseX::NonMoose</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Moose;
  use Moose ();
  use Moose::Exporter;
  Moose::Exporter-&gt;setup_import_methods;
  sub init_meta {
      shift;
      my %options = @_;
      Moose-&gt;init_meta(%options);
      Moose::Util::MetaRole::apply_metaclass_roles(
          for_class               =&gt; $options{for_class},
          metaclass_roles         =&gt; ['MooseX::NonMoose::Meta::Role::Class'],
          constructor_class_roles =&gt;
              ['MooseX::NonMoose::Meta::Role::Constructor'],
      );
      return Moose::Util::find_meta($options{for_class});
  }</code></pre><h2>DESCRIPTION</h2>
<p>This trait implements inlining of the constructor for classes using the MooseX::NonMoose::Meta::Role::Class metaclass trait; it has no effect unless that trait is also used. See those docs and the docs for MooseX::NonMoose for more information.</p> <h2>AUTHOR</h2>
<p>Original author: Jesse Luehrs &lt;doy@tozt.net&gt;</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009-2025 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
