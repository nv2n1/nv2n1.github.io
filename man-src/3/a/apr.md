---
title: "APR(3)"
name: "apr"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr/"
description: "APR – Perl Interface for Apache Portable Runtime (libapr and libaprutil Libraries)"
---

<p>APR – Perl Interface for Apache Portable Runtime (libapr and libaprutil Libraries)</p> <h2>Synopsis</h2>
<pre><code>  use APR ();</code></pre><h2>Description</h2>
<p>On load this modules prepares the APR environment (initializes memory pools, data structures, etc.)</p>
<p>You don't need to use this module explicitly, since it's already loaded internally by all &quot;APR::*&quot; modules.</p> <h2>Using APR modules outside mod_perl 2.0</h2>
<p>You'd use the &quot;APR::*&quot; modules outside mod_perl 2.0, just like you'd use it with mod_perl 2.0. For example to get a random unique string you could call:</p>

<pre>  % perl -MAPR::UUID -le 'print APR::UUID-&gt;new-&gt;format'
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
