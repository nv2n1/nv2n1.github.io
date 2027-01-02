---
title: "Syntax::Keyword::Dynamically(3)"
name: "syntax-keyword-dynamically"
section: "3"
letter: "s"
url: "/docs/linux/man/3-syntax-keyword-dynamically/"
description: "\"Syntax::Keyword::Dynamically\" – dynamically change the value of a variable"
---

<p>&quot;Syntax::Keyword::Dynamically&quot; – dynamically change the value of a variable</p> <h2>SYNOPSIS</h2>
<pre><code>   use Syntax::Keyword::Dynamically;
   my $logger = ...;
   sub operate
   {
      dynamically $logger-&gt;level = LOG_DEBUG;
      do_things();
   }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a syntax plugin that implements a single keyword, &quot;dynamically&quot;, which alters the behaviour of a scalar assignment operation. Syntactically and semantically it is similar to the built-in perl keyword &quot;local&quot;, but is implemented somewhat differently to give two key advantages over regular &quot;local&quot;:</p>
<ul> <li>You can &quot;dynamically&quot; assign to lvalue functions and accessors.</li> <li>You can &quot;dynamically&quot; assign to regular lexical variables.</li>
</ul>
<p>Semantically, the behaviour can be considered equivalent to</p>

<pre>   {
      my $old = $VAR;
      $VAR = &quot;new value&quot;;
      ...
      $VAR = $old;
   }
</pre>
<p>Except that the old value will also be restored in the case of exceptions, &quot;goto&quot;, &quot;next/last/redo&quot; or similar ways to leave the controlling block scope.</p> <h2>KEYWORDS</h2> <h3>dynamically</h3>
<pre>   {
      dynamically LVALUE = EXPR;
      ...
   }
</pre>
<p>The &quot;dynamically&quot; keyword modifies the behaviour of the following expression. which must be a scalar assignment. Before the new value is assigned to the lvalue, its current value is captured and stored internally within the Perl interpreter. When execution leaves the controlling block for whatever reason, as part of block scope cleanup the saved value is restored.</p>
<p>The LVALUE may be any kind of expression that allows normal scalar assignment; lexical or package scalar variables, elements of arrays or hashes, or the result of calling an &quot;:lvalue&quot; function or method.</p>
<p>If the LVALUE has any GET magic associated with it (including a &quot;FETCH&quot; method of a tied scalar) then this will be executed exactly once when the &quot;dynamically&quot; expression is evaluated.</p>
<p>If the LVALUE has any SET magic associated with it (including a &quot;STORE&quot; method of a tied scalar) then this will be executed exactly once when the &quot;dynamically&quot; expression is evaluated, and again a second time when the controlling scope is unwound.</p>
<p>When the LVALUE being assigned to is a hash element, e.g. one of the following forms</p>

<pre>   dynamically $hash{key} = EXPR;
   dynamically $href-&gt;{key} = EXPR;
</pre>
<p>the assignment additionally ensures to remove the key if it is newly-added, and restores by adding the key back again if it had been deleted in the meantime.</p> <h2>WITH Future::AsyncAwait</h2>
<p>As of Future::AsyncAwait version 0.32, cross-module integration tests assert that the &quot;dynamically&quot; correctly works across an &quot;await&quot; boundary.</p>

<pre>   use Future::AsyncAwait;
   use Syntax::Keyword::Dynamically;
   our $var;
   async sub trial
   {
      dynamically $var = &quot;value&quot;;
      await func();
      say &quot;Var is still $var&quot;;
   }
</pre>
<p>When context-switching between scopes in which a variable is &quot;dynamically&quot; modified, the value of the variable will be swapped in and out, possibly multiple times if necessary, to ensure the visible value remains as expected.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
