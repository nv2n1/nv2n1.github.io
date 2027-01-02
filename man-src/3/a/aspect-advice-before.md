---
title: "Aspect::Advice::Before(3)"
name: "aspect-advice-before"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-advice-before/"
description: "Aspect::Advice::Before – Execute code before a function is called"
---

<p>Aspect::Advice::Before – Execute code before a function is called</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  before {
  
      # Trace all calls to your module
      print STDERR "Called my function " . $_-&gt;sub_name . "\n";
  
      # Shortcut calls to foo() to always be true
      if ( $_-&gt;short_name eq 'foo' ) {
          return $_-&gt;return_value(1);
      }
  
      # Add an extra flag to bar() but call as normal
      if ( $_-&gt;short_name eq 'bar' ) {
          $_-&gt;args( $_-&gt;args, 'flag' );
      }
  } call qr/^ MyModule::\w+ $/</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;before&quot; advice type is used to execute advice code prior to entry into a target function. It is implemented by <b>Aspect::Advice::Before</b>.</p>
<p>As well as creating side effects that run before the main code, the &quot;before&quot; advice type is particularly useful for changing parameters or shortcutting calls to functions entirely and replacing the value they would normally return with a different value.</p>
<p>Please note that the &quot;highest&quot; pointcut (Aspect::Pointcut::Highest) is incompatible with &quot;before&quot;. Creating a &quot;before&quot; advice with a pointcut tree that contains a &quot;highest&quot; pointcut will result in an exception.</p>
<p>If speed is important to your program then &quot;before&quot; is particular interesting as the &quot;before&quot; implementation is the only one that can take advantage of tail calls via Perl's &quot;goto&quot; function, where the rest of the advice types need the more costly Sub::Uplevel to keep <b>caller()</b> returning correctly.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
