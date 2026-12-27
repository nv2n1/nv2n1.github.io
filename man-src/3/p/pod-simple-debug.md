---
title: "Pod::Simple::Debug(3)"
name: "pod-simple-debug"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-debug/"
description: "Pod::Simple::Debug – put Pod::Simple into trace/debug mode"
---

<p>Pod::Simple::Debug -- put Pod::Simple into trace/debug mode</p> <h2>SYNOPSIS</h2>
<pre><code> use Pod::Simple::Debug (5);  # or some integer</code></pre><p>Or:</p><pre><code> my $debuglevel;
 use Pod::Simple::Debug (\$debuglevel, 0);
 ...some stuff that uses Pod::Simple to do stuff, but which
  you don't want debug output from...
 $debug_level = 4;
 ...some stuff that uses Pod::Simple to do stuff, but which
  you DO want debug output from...
 $debug_level = 0;</code></pre><h2>DESCRIPTION</h2>
<p>This is an internal module for controlling the debug level (a.k.a. trace level) of Pod::Simple. This is of interest only to Pod::Simple developers.</p> <h2>CAVEATS</h2>
<p>Note that you should load this module <i>before</i> loading Pod::Simple (or any Pod::Simple-based class). If you try loading Pod::Simple::Debug after &amp;Pod::Simple::DEBUG is already defined, Pod::Simple::Debug will throw a fatal error to the effect that &quot;It's too late to call Pod::Simple::Debug&quot;.</p>
<p>Note that the &quot;use Pod::Simple::Debug (\$x, <i>somenum</i>)&quot; mode will make Pod::Simple (et al) run rather slower, since &amp;Pod::Simple::DEBUG won't be a constant sub anymore, and so Pod::Simple (et al) won't compile with constant-folding.</p> <h2>GUTS</h2>
<p>Doing this:</p>

<pre>  use Pod::Simple::Debug (5);  # or some integer
</pre>
<p>is basically equivalent to:</p>

<pre>  BEGIN { sub Pod::Simple::DEBUG () {5} }  # or some integer
  use Pod::Simple ();
</pre>
<p>And this:</p>

<pre>  use Pod::Simple::Debug (\$debug_level,0);  # or some integer
</pre>
<p>is basically equivalent to this:</p>

<pre>  my $debug_level;
  BEGIN { $debug_level = 0 }
  BEGIN { sub Pod::Simple::DEBUG () { $debug_level }
  use Pod::Simple ();
</pre> <h2>SEE ALSO</h2>
<p>Pod::Simple</p>
<p>The article &quot;Constants in Perl&quot;, in <i>The Perl Journal</i> issue 21. See &lt;http://interglacial.com/tpj/21/&gt;</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
