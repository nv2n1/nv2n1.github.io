---
title: "Math::Prime::Util::MemFree(3)"
name: "math-prime-util-memfree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-prime-util-memfree/"
description: "Math::Prime::Util::MemFree – An auto-free object for Math::Prime::Util"
---

<p>Math::Prime::Util::MemFree – An auto-free object for Math::Prime::Util</p> <h2>VERSION</h2>
<p>Version 0.74</p> <h2>SYNOPSIS</h2>
<pre><code>  use Math::Prime::Util;
  {
    my $mf = Math::Prime::Util::MemFree-&gt;new;
    # ... do things with Math::Prime::Util ...
  }
  # When the last object leaves scope, prime_memfree is called.</code></pre><h2>DESCRIPTION</h2>
<p>This is a more robust way of making sure any cached memory is freed, as it will be handled by the last &quot;MemFree&quot; object leaving scope. This means if your routines were inside an eval that died, things will still get cleaned up. If you call another function that uses a MemFree object, the cache will stay in place because you still have an object.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<p>Creates a new auto-free object. This object has no methods and has no data. When it leaves scope it will call &quot;prime_memfree&quot;, thereby releasing any extra memory that the Math::Prime::Util module may have allocated.</p>
<p>Memory is not freed until the last object goes out of scope. &quot;prime_memfree&quot; may always be called manually. All memory is freed at &quot;END&quot; time, so this is mainly for long running programs that want extra control over memory use.</p> <h2>AUTHORS</h2>
<p>Dana Jacobsen &lt;dana@acm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012 by Dana Jacobsen &lt;dana@acm.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
