---
title: "Aspect::Pointcut::Throwing(3)"
name: "aspect-pointcut-throwing"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-pointcut-throwing/"
description: "Aspect::Pointcut::Throwing – Exception typing pointcut"
---

<p>Aspect::Pointcut::Throwing – Exception typing pointcut</p>

<pre>  use Aspect;
  
  # Catch a Foo::Exception object exception
  after {
      $_-&gt;return_value(1)
  } throwing 'Foo::Exception';
</pre> <h2>DESCRIPTION</h2>
<p>The <b>Aspect::Pointcut::Throwing</b> pointcut is used to match situations in which an <b>after()</b> advice block wishes to intercept the throwing of a specific exception string or object.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
