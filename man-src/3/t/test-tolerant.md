---
title: "Test::Tolerant(3)"
name: "test-tolerant"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-tolerant/"
description: "Test::Tolerant – test routines for testing numbers against tolerances"
---

<p>Test::Tolerant – test routines for testing numbers against tolerances</p> <h2>VERSION</h2>
<p>version 1.710</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::Tolerant;
  my $total = rand(6) + rand(6) + rand(6);
  is_tol(10, [ qw( 3 to 18 ) ], "got an acceptable result from random dice");
  done_testing;</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>is_tol</h3>
<pre>  is_tol($have, $want_spec, $comment);
</pre>
<p>&quot;is_tol&quot; is the only routine provided by Test::Tolerant, and is exported by default. It beahves like &quot;is&quot; from Test::More, asserting that two values must be equal, but it will always use numeric equality, and the second argument is not always used as the right hand side of comparison directly, but it used to produce a Number::Tolerant to compare to.</p>
<p>$have_spec can be:</p>

<pre>  * a Number::Tolerant object
  * an arrayref of args to Number::Tolerant-&gt;new
  * a string to be passed to Number::Tolerant-&gt;from_string
    * a literal number falls under this group
</pre>
<p>If the value is outside of spec, you'll get a diagnostic message something like this:</p>

<pre>  given value is outside acceptable tolerances
      have: 3
      want: 5 &lt; x
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
