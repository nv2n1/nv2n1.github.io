---
title: "Aspect::Advice::Around(3)"
name: "aspect-advice-around"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-advice-around/"
description: "Aspect::Advice::Around – Execute code both before and after a function"
---

<p>Aspect::Advice::Around – Execute code both before and after a function</p> <h2>SYNOPSIS</h2>
<pre><code>  use Aspect;
  
  around {
      # Trace all calls to your module
      print STDERR "Called my function " . $_-&gt;sub_name . "\n";
  
      # Lexically alter a global for this function
      local $MyModule::MAXSIZE = 1000;
  
      # Continue and execute the function
      $_-&gt;run_original;
  
      # Suppress exceptions for the call
      $_-&gt;return_value(1) if $_-&gt;exception;
  
  } call qr/^ MyModule::\w+ $/;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;around&quot; advice type is used to execute code on either side of a function, allowing deep and precise control of how the function will be called when none of the other advice types are good enough.</p>
<p>Using &quot;around&quot; advice is also critical if you want to lexically alter the environment in which the call will be made (as in the example above where a global variable is temporarily changed).</p>
<p>This advice type is also the most computationally expensive to run, so if your problem can be solved with the use of a different advice type, particularly &quot;before&quot;, you should use that instead.</p>
<p>Please note that unlike the other advice types, your code in &quot;around&quot; is required to trigger the execution of the target function yourself with the &quot;proceed&quot; method. If you do not &quot;proceed&quot; and also do not set either a &quot;return_value&quot; or &quot;exception&quot;, the function call will return &quot;undef&quot; in scalar context or the null list &quot;()&quot; in list context.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
