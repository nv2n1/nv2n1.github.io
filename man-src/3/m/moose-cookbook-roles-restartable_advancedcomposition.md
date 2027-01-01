---
title: "Moose::Cookbook::Roles::Restartable_AdvancedComposition(3)"
name: "moose-cookbook-roles-restartable_advancedcomposition"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-cookbook-roles-restartable_advancedcomposition/"
description: "Moose::Cookbook::Roles::Restartable_AdvancedComposition – Advanced Role Composition - method exclusion and aliasing"
---

<p>Moose::Cookbook::Roles::Restartable_AdvancedComposition – Advanced Role Composition - method exclusion and aliasing</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package Restartable;
  use Moose::Role;
  has 'is_paused' =&gt; (
      is      =&gt; 'rw',
      isa     =&gt; 'Bool',
      default =&gt; 0,
  );
  requires 'save_state', 'load_state';
  sub stop { 1 }
  sub start { 1 }
  package Restartable::ButUnreliable;
  use Moose::Role;
  with 'Restartable' =&gt; {
      -alias =&gt; {
          stop  =&gt; '_stop',
          start =&gt; '_start'
      },
      -excludes =&gt; [ 'stop', 'start' ],
  };
  sub stop {
      my $self = shift;
      $self-&gt;explode() if rand(1) &gt; .5;
      $self-&gt;_stop();
  }
  sub start {
      my $self = shift;
      $self-&gt;explode() if rand(1) &gt; .5;
      $self-&gt;_start();
  }
  package Restartable::ButBroken;
  use Moose::Role;
  with 'Restartable' =&gt; { -excludes =&gt; [ 'stop', 'start' ] };
  sub stop {
      my $self = shift;
      $self-&gt;explode();
  }
  sub start {
      my $self = shift;
      $self-&gt;explode();
  }</code></pre><h2>DESCRIPTION</h2>
<p>In this example, we demonstrate how to exercise fine-grained control over what methods we consume from a role. We have a &quot;Restartable&quot; role which provides an &quot;is_paused&quot; attribute, and two methods, &quot;stop&quot; and &quot;start&quot;.</p>
<p>Then we have two more roles which implement the same interface, each putting their own spin on the &quot;stop&quot; and &quot;start&quot; methods.</p>
<p>In the &quot;Restartable::ButUnreliable&quot; role, we want to provide a new implementation of &quot;stop&quot; and &quot;start&quot;, but still have access to the original implementation. To do this, we alias the methods from &quot;Restartable&quot; to private methods, and provide wrappers around the originals (1).</p>
<p>Note that aliasing simply <i>adds</i> a name, so we also need to exclude the methods with their original names.</p>

<pre>  with 'Restartable' =&gt; {
      -alias =&gt; {
          stop  =&gt; '_stop',
          start =&gt; '_start'
      },
      -excludes =&gt; [ 'stop', 'start' ],
  };
</pre>
<p>In the &quot;Restartable::ButBroken&quot; role, we want to provide an entirely new behavior for &quot;stop&quot; and &quot;start&quot;. We exclude them entirely when composing the &quot;Restartable&quot; role into &quot;Restartable::ButBroken&quot;.</p>
<p>It's worth noting that the &quot;-excludes&quot; parameter also accepts a single string as an argument if you just want to exclude one method.</p>

<pre>  with 'Restartable' =&gt; { -excludes =&gt; [ 'stop', 'start' ] };
</pre> <h2>CONCLUSION</h2>
<p>Exclusion and renaming are a power tool that can be handy, especially when building roles out of other roles. In this example, all of our roles implement the &quot;Restartable&quot; role. Each role provides same API, but each has a different implementation under the hood.</p>
<p>You can also use the method aliasing and excluding features when composing a role into a class.</p> <h2>FOOTNOTES</h2>
<dl> 
<dt>(1)</dt> 
<dd>The mention of wrapper should tell you that we could do the same thing using method modifiers, but for the sake of this example, we don't.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
