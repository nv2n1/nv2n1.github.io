---
title: "MooseX::UndefTolerant::Attribute(3)"
name: "moosex-undeftolerant-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-undeftolerant-attribute/"
description: "MooseX::UndefTolerant::Attribute – Make your attribute(s) tolerant to undef initialization"
---

<p>MooseX::UndefTolerant::Attribute – Make your attribute(s) tolerant to undef initialization</p> <h2>VERSION</h2>
<p>version 0.21</p> <h2>SYNOPSIS</h2>
<pre><code>  package My:Class;
  use Moose;
  use MooseX::UndefTolerant::Attribute;
  has 'bar' =&gt; (
      traits =&gt; [ qw(MooseX::UndefTolerant::Attribute)],
      is =&gt; 'ro',
      isa =&gt; 'Num',
      predicate =&gt; 'has_bar'
  );
  # Meanwhile, under the city...
  # Doesn't explode
  my $class = My::Class-&gt;new(bar =&gt; undef);
  $class-&gt;has_bar # False!</code></pre><h2>DESCRIPTION</h2>
<p>Applying this trait to your attribute makes its initialization tolerant of of undef. If you specify the value of undef to any of the attributes they will not be initialized (or will be set to the default, if applicable). Effectively behaving as if you had not provided a value at all.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-UndefTolerant&gt; (or bug-MooseX-UndefTolerant@rt.cpan.org &lt;mailto:bug-MooseX-UndefTolerant@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat at cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
