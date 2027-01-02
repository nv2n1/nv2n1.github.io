---
title: "Aspect::Modular(3)"
name: "aspect-modular"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-modular/"
description: "Aspect::Modular – First generation base class for reusable aspects"
---

<p>Aspect::Modular – First generation base class for reusable aspects</p> <h2>SYNOPSIS</h2>
<pre><code>  # Subclassing to create a reusable aspect
  package Aspect::Library::ConstructorTracer;
  
  use strict;
  use base 'Aspect::Modular';
  use Aspect::Advice::After ();
  
  sub get_advice {
     my $self     = shift;
     my $pointcut = shift;
     return Aspect::Advice::After-&gt;new(
         lexical  =&gt; $self-&gt;lexical,
         pointcut =&gt; $pointcut,
         code     =&gt; sub {
             print 'Created object: ' . shift-&gt;return_value . "\n";
         },
     );
  }
  # Using the new aspect
  package main;
  
  use Aspect;
  
  # Print message when constructing new Person
  aspect ConstructorTracer =&gt; call 'Person::new';</code></pre><h2>DESCRIPTION</h2>
<p>All reusable aspect inherit from this class.</p>
<p>Such aspects are created in user code, using the &quot;aspect()&quot; sub exported by Aspect. You call &quot;aspect()&quot; with the class name of the reusable aspect (it must exist in the package &quot;Aspect::Library&quot;), and any parameters (pointcuts, class names, code to run, etc.) the specific aspect may require.</p>
<p>The Wormhole aspect, for example, expects 2 pointcut specs for the wormhole source and target, while the Profiler aspect expects a pointcut object, to select the subs to be profiled.</p>
<p>You create a reusable aspect by subclassing this class, and providing one <i>template method</i>: &quot;get_advice()&quot;. It is called with all the parameters that were sent when user code created the aspect, and is expected to return Aspect::Advice object/s, that will be installed while the reusable aspect is still in scope. If the &quot;aspect()&quot; sub is called in void context, the reusable aspect is installed until class reloading or interpreter shutdown.</p>
<p>Typical things a reusable aspect may want to do:</p>
<ul> <li>Install advice on pointcuts specified by the caller</li> <li>Push (vs. OOP pull) subs and base classes into classes specified by the caller</li>
</ul> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
