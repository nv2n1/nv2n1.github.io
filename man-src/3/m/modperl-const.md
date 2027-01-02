---
title: "ModPerl::Const(3)"
name: "modperl-const"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-const/"
description: "ModPerl::Const – ModPerl Constants"
---

<p>ModPerl::Const -- ModPerl Constants</p> <h2>Synopsis</h2>
<pre><code>  # make the constants available but don't import them
  use ModPerl::Const -compile =&gt; qw(constant names ...);
  
  # w/o the =&gt; syntax sugar
  use ModPerl::Const ("-compile", qw(constant names ...));
  
  # compile and import the constants
  use ModPerl::Const qw(constant names ...);</code></pre><h2>Description</h2>
<p>This package contains constants specific to mod_perl features.</p>
<p>Refer to &quot;the Apache2::Const description section&quot; for more information.</p> <h2>Constants</h2> <h3>Other Constants</h3>
<p><i>&quot;ModPerl::EXIT&quot;</i><i></i></p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;ModPerl::Util::exit&quot;.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
