---
title: "Aspect::Pointcut::And(3)"
name: "aspect-pointcut-and"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-and/"
description: "Aspect::Pointcut::And – Logical 'and' pointcut"
---

<p>Aspect::Pointcut::And – Logical 'and' pointcut</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  # High-level creation
  my $pointcut1 = call 'one' &amp; call 'two' &amp; call 'three';
  
  # Manual creation
  my $pointcut2 = Aspect::Pointcut::And-&gt;new(
      Aspect::Pointcut::Call-&gt;new('one'),
      Aspect::Pointcut::Call-&gt;new('two'),
      Aspect::Pointcut::Call-&gt;new('three'),
  );</code></pre><h2>DESCRIPTION</h2>
<p><b>Aspect::Pointcut::And</b> is a logical condition, which is used to create higher-order conditions from smaller parts.</p>
<p>It takes two or more conditions, and applies appropriate logic during the various calculations that produces a logical set-wise 'and' result.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
