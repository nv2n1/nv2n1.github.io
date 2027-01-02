---
title: "Sub::Infix(3)"
name: "sub-infix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-infix/"
description: "Sub::Infix – create a fake infix operator"
---

<p>Sub::Infix – create a fake infix operator</p> <h2>SYNOPSIS</h2>
<pre><code>   use Sub::Infix;
   
   # Operator needs to be defined (or imported) at compile time.
   BEGIN { *plus = infix { $_[0] + $_[1] } };
   
   my $five = 2 |plus| 3;</code></pre><h2>DESCRIPTION</h2>
<p>Sub::Infix creates fake infix operators using overloading. It doesn't use source filters, or Devel::Declare, or any of that magic. (Though Devel::Declare isn't magic enough to define infix operators anyway; I know; I've tried.) It's pure Perl, has no non-core dependencies, and runs on Perl 5.6.</p>
<p>The price you pay for its simplicity is that you cannot define an operator that can be used like this:</p>

<pre>   my $five = 2 plus 3;
</pre>
<p>Instead, the operator needs to be wrapped with real Perl operators in one of three ways:</p>

<pre>   my $five = 2 |plus| 3;
   my $five = 2 /plus/ 3;
   my $five = 2 &lt;&lt;plus&gt;&gt; 3;
</pre>
<p>The advantage of this is that it gives you three different levels of operator precedence.</p>
<p>You can also call the function a slightly less weird way:</p>

<pre>   my $five = plus-&gt;(2, 3);
</pre> <h3>How does it work?</h3>
<p>&quot;2 |plus| 3&quot; is parsed by perl as: &quot;2 | ( &amp;plus() | 3 )&quot;.</p>
<p>&amp;plus() returns an object that overloads the &quot;|&quot; operator; let's call that $obj.</p>
<p>The overloaded &quot;$obj | 3&quot; operation stashes 3 inside $obj noting that the number is the right operand, and returns $obj.</p>
<p>Then &quot;2 | $obj&quot; is evaluated, stashing 2 inside $obj as the left operand. At this point, the object notices that it has both operands, and calls the coderef from the definition of the operator, passing it both operands.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Sub-Infix&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://code.activestate.com/recipes/384122-infix-operators/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
