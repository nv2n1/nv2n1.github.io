---
title: "Aspect::Guard(3)"
name: "aspect-guard"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-guard/"
description: "Aspect::Guard – General purpose guard object for destroy-time actions"
---

<p>Aspect::Guard – General purpose guard object for destroy-time actions</p> <h2>SYNOPSIS</h2>
<pre><code>  SCOPE: {
  
      my $guard = Aspect::Guard-&gt;new( sub {
          print "Goodbye World!\n";
      } );
  
  }
  # Prints here as it exits the scope</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Aspect::Guard</b> class shipping with Aspect is a convenience module for creating &quot;CODE&quot; based objects that execute when they fall out of scope.</p>
<p>It's usage is effectively summarised by the synopsis.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $guard = Aspect::Guard-&gt;new( sub { do_something(); } );
</pre>
<p>The &quot;new&quot; method creates a new guard object. It takes a single &quot;CODE&quot; references as a parameter, which it will bless into the guard class, which will execute the code reference when it's &quot;DESTROY&quot; hook is called.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
