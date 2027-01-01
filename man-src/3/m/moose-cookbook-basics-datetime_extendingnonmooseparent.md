---
title: "Moose::Cookbook::Basics::DateTime_ExtendingNonMooseParent(3)"
name: "moose-cookbook-basics-datetime_extendingnonmooseparent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-basics-datetime_extendingnonmooseparent/"
description: "Moose::Cookbook::Basics::DateTime_ExtendingNonMooseParent – Extending a non-Moose parent class"
---

<p>Moose::Cookbook::Basics::DateTime_ExtendingNonMooseParent – Extending a non-Moose parent class</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::DateTime;
  use Moose;
  use MooseX::NonMoose;
  use DateTime::Calendar::Mayan;
  extends qw( DateTime );
  has 'mayan_date' =&gt; (
      is        =&gt; 'ro',
      isa       =&gt; 'DateTime::Calendar::Mayan',
      init_arg  =&gt; undef,
      lazy      =&gt; 1,
      builder   =&gt; '_build_mayan_date',
      clearer   =&gt; '_clear_mayan_date',
      predicate =&gt; 'has_mayan_date',
  );
  after 'set' =&gt; sub {
      $_[0]-&gt;_clear_mayan_date;
  };
  sub _build_mayan_date {
      DateTime::Calendar::Mayan-&gt;from_object( object =&gt; $_[0] );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This recipe demonstrates how to use Moose to subclass a parent which is not Moose based. This recipe only works if the parent class uses a blessed hash reference for object instances. If your parent is doing something funkier, you should check out MooseX::NonMoose::InsideOut and MooseX::InsideOut.</p>
<p>The meat of this recipe is contained in MooseX::NonMoose, which does all the grunt work for you.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
