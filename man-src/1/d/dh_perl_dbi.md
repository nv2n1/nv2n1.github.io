---
title: "dh_perl_dbi(1)"
name: "dh_perl_dbi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_perl_dbi/"
description: "dh_perl_dbi – add dependencies required for DBI modules"
---

<p>dh_perl_dbi – add dependencies required for DBI modules</p> <h2>SYNOPSIS</h2>
<pre><code>dh_perl_dbi [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_perl_dbi is a debhelper program that is responsible for adding a dependency on perl-dbdabi-* to the ${perl:Depends} substitution variable. Such a dependency is required for packages that use the DBD&lt;&gt;DBI binary interface; do <i>not</i> use this for packages that only use the DBI module.</p>
<p>A debhelper addon is also provided. This makes it possible to just use</p>

<pre>  #!/usr/bin/make -f
  %:
          dh $@ --with perl_dbi
</pre>
<p>for <i>debian/rules</i>.</p>
<p>Alternatively, since libdbi-perl/1.642-1 you can just build depend on <b>dh-sequence-perl-dbi</b> and omit the &quot;--with perl_dbi&quot; part.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>&lt;http://bugs.debian.org/577209&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010, Ansgar Burchardt &lt;ansgar@debian.org&gt;</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
