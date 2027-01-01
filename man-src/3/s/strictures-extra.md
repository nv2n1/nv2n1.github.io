---
title: "strictures::extra(3)"
name: "strictures-extra"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strictures-extra/"
description: "strictures::extra – enable or disable strictures additional checks"
---

<p>strictures::extra – enable or disable strictures additional checks</p> <h2>SYNOPSIS</h2>
<pre><code>  no strictures::extra;
  # will not enable indirect, multidimensional, or bareword filehandle checks
  use strictures;</code></pre><h2>DESCRIPTION</h2>
<p>Enable or disable strictures additional checks, preventing checks for &quot;.git&quot; or other VCS directories.</p>
<p>Equivalent to setting the &quot;PERL_STRICTURES_EXTRA&quot; environment variable.</p> <h2>AUTHORS</h2>
<p>See strictures for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See strictures for the copyright and license.</p>
