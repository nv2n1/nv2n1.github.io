---
title: "Aspect::Pointcut::Highest(3)"
name: "aspect-pointcut-highest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-highest/"
description: "Aspect::Pointcut::Highest – Pointcut for preventing recursive matching"
---

<p>Aspect::Pointcut::Highest – Pointcut for preventing recursive matching</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  # High-level creation
  my $pointcut1 = highest;
  
  # Manual creation
  my $pointcut2 = Aspect::Pointcut::Highest-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>For aspects including timers and other Aspect::Advice::Around-based advice, recursion can be significant problem.</p>
<p>The &quot;highest&quot; pointcut solves this problem by matching only on the highest invocation of a function. If the function is called again recursively within the first call, at any depth, the deeper calls will be not match and the advice will not be executed.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
