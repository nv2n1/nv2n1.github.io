---
title: "MooseX::Types::Moose(3)"
name: "moosex-types-moose"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-moose/"
description: "MooseX::Types::Moose – Type exports that match the types shipped with Moose"
---

<p>MooseX::Types::Moose – Type exports that match the types shipped with Moose</p> <h2>VERSION</h2>
<p>version 0.51</p> <h2>SYNOPSIS</h2>
<pre><code>  package Foo;
  use Moose;
  use MooseX::Types::Moose qw( ArrayRef Int Str );
  use Carp qw( croak );
  has 'name',
    is  =&gt; 'rw',
    isa =&gt; Str;
  has 'ids',
    is  =&gt; 'rw',
    isa =&gt; ArrayRef[Int];
  sub add {
      my ($self, $x, $y) = @_;
      croak 'First arg not an Int'  unless is_Int($x);
      croak 'Second arg not an Int' unless is_Int($y);
      return $x + $y;
  }
  1;</code></pre><h2>DESCRIPTION</h2>
<p>This package contains a virtual library for MooseX::Types that is able to export all types known to Moose. See MooseX::Types for general usage information.</p> <h2>METHODS</h2> <h3>type_storage</h3>
<p>Overrides MooseX::Types::Base' &quot;type_storage&quot; to provide a hash reference containing all built-in Moose types.</p> <h2>SEE ALSO</h2>
<p>Moose, Moose::Util::TypeConstraints</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types&gt; (or bug-MooseX-Types@rt.cpan.org &lt;mailto:bug-MooseX-Types@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Robert &quot;phaylon&quot; Sedlacek &lt;rs@474.at&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Robert &quot;phaylon&quot; Sedlacek.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
