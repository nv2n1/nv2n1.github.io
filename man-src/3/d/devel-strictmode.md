---
title: "Devel::StrictMode(3)"
name: "devel-strictmode"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-strictmode/"
description: "Devel::StrictMode – determine whether strict (but slow) tests should be enabled"
---

<p>Devel::StrictMode – determine whether strict (but slow) tests should be enabled</p> <h2>SYNOPSIS</h2>
<pre><code>   package MyClass;
   
   use Moose;
   use Devel::StrictMode;
   
   has input_data =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; STRICT ? "HashRef[ArrayRef[Str]]" : "HashRef",
      required =&gt; 1,
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides you with a constant &quot;STRICT&quot; which you can use to determine whether additional strict (but slow) runtime tests are executed by your code.</p>
<p>&quot;STRICT&quot; is true if any of the following environment variables have been set to true:</p>

<pre>   PERL_STRICT
   EXTENDED_TESTING
   AUTHOR_TESTING
   RELEASE_TESTING
</pre>
<p>&quot;STRICT&quot; is false otherwise.</p>
<p>It is anticipated that you might set one or more of the above variables to true while running your test suite, but leave them all false in your production scenario.</p>
<p>Although not exported by default, a constant &quot;LAX&quot; is also provided, which returns the opposite of &quot;STRICT&quot;.</p> <h3>Using STRICT with Moose/Moo/Mouse attributes</h3>
<p>Type constraint checks (&quot;isa&quot;) are conducted at run time. Slow checks can slow down your constructor and accessors. As shown above, &quot;STRICT&quot; can be used to alternate between a slower by stricter type constraint check, and a faster but looser one.</p>
<p>Don't try this if your attribute coerces. It will subtly break things.</p> <h3>Using STRICT to perform assertions in function and method calls</h3>
<p>You may protect blocks of assertions with an &quot;if (STRICT) { ... }&quot; conditional to ensure that they only run in your testing environment.</p>

<pre>   sub fibonacci
   {
      my $n = $_[0];
      
      if (STRICT)
      {
         die &quot;expected exactly one argument&quot;
            unless @_ == 1;
         die &quot;expected argument to be a natural number&quot;
            unless $n =~ /\A[0-9]+\z/;
      }
      
      $n &lt; 2 ? $n : fibonacci($n-1)+fibonacci($n-2);
   }
</pre>
<p>Because &quot;STRICT&quot; is a constant, the Perl compiler will completely optimize away the &quot;if&quot; block when running in your production environment.</p> <h3>Using STRICT with pragmata</h3>
<p>Thanks to if it's easy to use &quot;STRICT&quot; to conditionally load pragmata.</p>

<pre>   use Devel::StrictMode;
   use strict;
   use warnings STRICT ? qw(FATAL all) : qw(all);
   
   no if STRICT, &quot;bareword::filehandles&quot;;
   no if STRICT, &quot;autovivification&quot;;
</pre>
<p>See also autovivification, bareword::filehandles, indirect, multidimensional, etc.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Devel-StrictMode&gt;.</p> <h2>SEE ALSO</h2>
<p>strictures.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
