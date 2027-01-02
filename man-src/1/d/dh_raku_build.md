---
title: "dh_raku_build(1)"
name: "dh_raku_build"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_raku_build/"
description: "dh_raku_build – automatically build Raku module packages"
---

<p>dh_raku_build -- automatically build Raku module packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_raku_build</code></pre><h2>DESCRIPTION</h2>
<p>This script calls &quot;install-dist.p6&quot; to build a Raku module package.</p>
<p>Then it injects rakudo dependencies information in &quot;${raku:Depends}&quot; variable.</p>
<p>In other word, your control file <b>must</b> have a line like:</p>

<pre>    Depends: ${raku:Depends}
</pre> <h3>HOME directory</h3>
<p>Before building the package, the &quot;HOME&quot; directory is set to &quot;debian/tmp/home&quot;. This directory is cleaned up after the build is done.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-debhelper/">debhelper</a>(7), <a href="/docs/linux/man/1-dh/">dh</a>(1)</p>
