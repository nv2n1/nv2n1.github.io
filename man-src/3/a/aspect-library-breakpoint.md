---
title: "Aspect::Library::Breakpoint(3)"
name: "aspect-library-breakpoint"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-library-breakpoint/"
description: "Aspect::Library::Breakpoint – A breakpoint aspect"
---

<p>Aspect::Library::Breakpoint – A breakpoint aspect</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  aspect Breakpoint =&gt; call qr/^Foo::refresh/;
  
  my $f1 = Foo-&gt;refresh_foo;
  my $f2 = Foo-&gt;refresh_bar;
  
  # The debugger will go into single statement mode for both methods</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Aspect::Library::Breakpoint&quot; is a reusable aspect for implementing breakpoints in the debugger in patterns that are more complex than the native debugger supports.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
