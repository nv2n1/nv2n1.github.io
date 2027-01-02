---
title: "MooseX::NonMoose::InsideOut(3)"
name: "moosex-nonmoose-insideout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-nonmoose-insideout/"
description: "MooseX::NonMoose::InsideOut – easy subclassing of non-Moose non-hashref classes"
---

<p>MooseX::NonMoose::InsideOut – easy subclassing of non-Moose non-hashref classes</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>SYNOPSIS</h2>
<pre><code>  package Term::VT102::NBased;
  use Moose;
  use MooseX::NonMoose::InsideOut;
  extends 'Term::VT102';
  has [qw/x_base y_base/] =&gt; (
      is      =&gt; 'ro',
      isa     =&gt; 'Int',
      default =&gt; 1,
  );
  around x =&gt; sub {
      my $orig = shift;
      my $self = shift;
      $self-&gt;$orig(@_) + $self-&gt;x_base - 1;
  };
  # ... (wrap other methods)
  no Moose;
  # no need to fiddle with inline_constructor here
  __PACKAGE__-&gt;meta-&gt;make_immutable;
  my $vt = Term::VT102::NBased-&gt;new(x_base =&gt; 0, y_base =&gt; 0);</code></pre> <h2>AUTHOR</h2>
<p>Original author: Jesse Luehrs &lt;doy@tozt.net&gt;</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009-2025 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
