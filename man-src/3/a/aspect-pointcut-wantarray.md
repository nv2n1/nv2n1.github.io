---
title: "Aspect::Pointcut::Wantarray(3)"
name: "aspect-pointcut-wantarray"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-wantarray/"
description: "Aspect::Pointcut::Wantarray – A pointcut for the run-time wantarray context"
---

<p>Aspect::Pointcut::Wantarray – A pointcut for the run-time wantarray context</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  # High-level creation
  my $pointcut1 = wantlist | wantscalar | wantvoid;
  
  # Manual creation
  my $pointcut2 = Padre::Pointcut::Or-&gt;new(
    Padre::Pointcut::Wantarray-&gt;new( 1 ),     # List
    Padre::Pointcut::Wantarray-&gt;new( 0 ),     # Scalar
    Padre::Pointcut::Wantarray-&gt;new( undef ), # Void
  );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Aspect::Pointcut::Wantarray&quot; pointcut allows the creation of aspects that only trap calls made in a particular calling context (list, scalar or void).</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
