---
title: "Aspect::Advice::After(3)"
name: "aspect-advice-after"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-advice-after/"
description: "Aspect::Advice::After – Execute code after a function is called"
---

<p>Aspect::Advice::After – Execute code after a function is called</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  after {
      # Trace all returning calls to your module
      print STDERR "Called my function " . $_-&gt;sub_name . "\n";
  
      # Suppress exceptions AND alter the results to foo()
      if ( $_-&gt;short_name eq 'foo' ) {
          if ( $_-&gt;exception ) {
              $_-&gt;return_value(1);
          } else {
              $_-&gt;return_value( $_-&gt;return_value + 1 );
          }
      }
  
  } call qr/^ MyModule::\w+ $/</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;after&quot; advice type is used to execute code after a function is called, regardless of whether or not the function returned normally or threw an exception.</p>
<p>The &quot;after&quot; advice type should be used when you need to potentially make multiple different changes to the returned value or the thrown exception.</p>
<p>If you only care about normally returned values you should use &quot;returning&quot; in the pointcut to exclude join points occuring due to exceptions.</p>
<p>If you only care about handling exceptions you should use &quot;throwing&quot; in the pointcut to exclude join points occuring due to normal return.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
