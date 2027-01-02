---
title: "Aspect::Pointcut::Returning(3)"
name: "aspect-pointcut-returning"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-returning/"
description: "Aspect::Pointcut::Returning – Function returning without exception"
---

<p>Aspect::Pointcut::Returning – Function returning without exception</p>

<pre>  use Aspect;
  
  # Don't trap Foo::Exception object exceptions
  after {
      $_-&gt;return_value(1)
  } call 'Foo::bar' &amp; returning;
</pre> <h2>DESCRIPTION</h2>
<p>The <b>Aspect::Pointcut::Returning</b> pointcut is used to match situations in which &quot;after&quot; advice should <b>NOT</b> run when the function is throwing an exception.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
