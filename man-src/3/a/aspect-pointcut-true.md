---
title: "Aspect::Pointcut::True(3)"
name: "aspect-pointcut-true"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-true/"
description: "Aspect::Pointcut::True – Pointcut that allows arbitrary Perl code"
---

<p>Aspect::Pointcut::True – Pointcut that allows arbitrary Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  # High-level creation
  my $pointcut1 = true { rand() &gt; 0.5 };
  
  # Manual creation
  my $pointcut2 = Aspect::Pointcut::True-&gt;new(
    sub { rand() &gt; 0.5 }
  );</code></pre><h2>DESCRIPTION</h2>
<p>Because Aspect's weaving phase technically occurs at run-time (relative to the overall process) it does not need to be limit itself only to conditions that are fully describable at compile-time.</p>
<p><b>Aspect::Pointcut::True</b> allows you to take advantage of this to create your own custom run-time pointcut conditions, although for safety and purity reasons you are not permitted to create custom conditions that interact with the Aspect::Point object for the call.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
