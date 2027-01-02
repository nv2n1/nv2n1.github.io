---
title: "lexical::underscore(3)"
name: "lexical-underscore"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lexical-underscore/"
description: "lexical::underscore – access your caller's lexical underscore"
---

<p>lexical::underscore – access your caller's lexical underscore</p> <h2>SYNOPSIS</h2>
<pre><code>   use 5.010;
   use lexical::underscore;
   use Test::More;
   
   sub is_uppercase {
      my $var = @_ ? shift : ${lexical::underscore()};
      return $var eq uc($var);
   }
   
   my $thing = 'FOO';
   my $works = 0;
   
   given ( $thing ) {
      when ( is_uppercase ) { $works++ }
   }
   
   ok($works);
   done_testing();</code></pre><h2>DESCRIPTION</h2>
<p>Starting with Perl 5.10, it is possible to create a lexical version of the Perl default variable $_. Certain Perl constructs like the &quot;given&quot; keyword automatically use a lexical $_ rather than the global $_.</p>
<p>It is occasionallly useful for a sub to be able to access its caller's $_ variable regardless of whether it was lexical or not. The &quot;(_)&quot; sub prototype is the official way to do so, however there are sometimes disadvantages to this; in particular it can only appear as the final required argument in a prototype, and there is no way of the sub differentiating between an explicitly passed argument and $_.</p>
<p>This caused me problems with Scalar::Does, because I wanted to enable the &quot;does&quot; function to be called as either:</p>

<pre>   does($thing, $role);
   does($role);  # assumes $thing = $_
</pre>
<p>With &quot;_&quot; in the prototype, $_ was passed to the function at the end of its argument list; effectively &quot;does($role, $thing)&quot;, making it impossible to tell which argument was the role.</p>
<p>Enter &quot;lexical::underscore&quot; which allows you to access your caller's lexical $_ variable as easily as:</p>

<pre>   ${lexical::underscore()}
</pre>
<p>You can access lexical $_ further up the call stack using:</p>

<pre>   ${lexical::underscore($level)}
</pre>
<p>If you happen to ask for $_ at a level where no lexical $_ is available, you get the global $_ instead.</p>
<p>This module does work on Perl 5.8 but as there is no lexical $_, always returns the global $_.</p> <h3>Technical Details</h3>
<p>The &quot;lexical::underscore&quot; function returns a scalar reference to either a lexical $_ variable somewhere up the call stack (using PadWalker magic), or to the global $_ if there was no lexical version.</p>
<p>Wrapping &quot;lexical::underscore&quot; in &quot;${ ... }&quot; dereferences the scalar reference, allowing you to access (and even assign to) it.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=lexical-underscore&gt;.</p> <h2>SEE ALSO</h2>
<p>PadWalker.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012, 2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
