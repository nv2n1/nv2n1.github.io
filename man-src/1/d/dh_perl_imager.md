---
title: "dh_perl_imager(1)"
name: "dh_perl_imager"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_perl_imager/"
description: "dh_perl_imager – add dependencies required for Imager modules"
---

<p>dh_perl_imager – add dependencies required for Imager modules</p> <h2>SYNOPSIS</h2>
<pre><code>dh_perl_imager [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_perl_imager is a debhelper program that is responsible for adding a dependency on perl-imagerapi-* to the ${perl:Depends} substitution variable. Such a dependency is required for packages that are <b>compiled</b> against Imager; do <i>not</i> use this for packages that only <b>use</b> the Imager module.</p>
<p>A debhelper addon is also provided. This makes it possible to just use</p>

<pre>  #!/usr/bin/make -f
  %:
          dh $@ --with perl_imager
</pre>
<p>for <i>debian/rules</i>.</p>
<p>Alternatively, since libimager-perl/1.007+dfsg-1 you can just build depend on <b>dh-sequence-perl-imager</b> and omit the &quot;--with perl_imager&quot; part.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>&lt;http://bugs.debian.org/693003&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, Ansgar Burchardt &lt;ansgar@debian.org&gt;</p>
<p>Copyright 2012, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
