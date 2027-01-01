---
title: "Moose::Cookbook::Roles::ApplicationToInstance(3)"
name: "moose-cookbook-roles-applicationtoinstance"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-roles-applicationtoinstance/"
description: "Moose::Cookbook::Roles::ApplicationToInstance – Applying a role to an object instance"
---

<p>Moose::Cookbook::Roles::ApplicationToInstance – Applying a role to an object instance</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyApp::Role::Job::Manager;
  use List::Util qw( first );
  use Moose::Role;
  has 'employees' =&gt; (
      is  =&gt; 'rw',
      isa =&gt; 'ArrayRef[Employee]',
  );
  sub assign_work {
      my $self = shift;
      my $work = shift;
      my $employee = first { !$_-&gt;has_work } @{ $self-&gt;employees };
      die 'All my employees have work to do!' unless $employee;
      $employee-&gt;work($work);
  }
  package main;
  my $lisa = Employee-&gt;new( name =&gt; 'Lisa' );
  MyApp::Role::Job::Manager-&gt;meta-&gt;apply($lisa);
  my $homer = Employee-&gt;new( name =&gt; 'Homer' );
  my $bart  = Employee-&gt;new( name =&gt; 'Bart' );
  my $marge = Employee-&gt;new( name =&gt; 'Marge' );
  $lisa-&gt;employees( [ $homer, $bart, $marge ] );
  $lisa-&gt;assign_work('mow the lawn');</code></pre><h2>DESCRIPTION</h2>
<p>In this recipe, we show how a role can be applied to an object. In this specific case, we are giving an employee managerial responsibilities.</p>
<p>Applying a role to an object is simple. The Moose::Meta::Role object provides an &quot;apply&quot; method. This method will do the right thing when given an object instance.</p>

<pre>  MyApp::Role::Job::Manager-&gt;meta-&gt;apply($lisa);
</pre>
<p>We could also use the &quot;apply_all_roles&quot; function from Moose::Util.</p>

<pre>  apply_all_roles( $person, MyApp::Role::Job::Manager-&gt;meta );
</pre>
<p>The main advantage of using &quot;apply_all_roles&quot; is that it can be used to apply more than one role at a time.</p>
<p>We could also pass parameters to the role we're applying:</p>

<pre>  MyApp::Role::Job::Manager-&gt;meta-&gt;apply(
      $lisa,
      -alias =&gt; { assign_work =&gt; 'get_off_your_lazy_behind' },
  );
</pre>
<p>We saw examples of how method exclusion and alias working in Moose::Cookbook::Roles::Restartable_AdvancedComposition.</p> <h2>CONCLUSION</h2>
<p>Applying a role to an object instance is a useful tool for adding behavior to existing objects. In our example, it is effective used to model a promotion.</p>
<p>It can also be useful as a sort of controlled monkey-patching for existing code, particularly non-Moose code. For example, you could create a debugging role and apply it to an object at runtime.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
