---
title: "dh_aspell-simple(1)"
name: "dh_aspell-simple"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_aspell-simple/"
description: "dh_aspell-simple – Call installdeb-aspell with --aspell-simple option"
---

<p>dh_aspell-simple – Call installdeb-aspell with --aspell-simple option</p> <h2>SYNOPSIS</h2>
<pre><code>dh_aspell-simple [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh-aspell-simple calls <b>installdeb-aspell</b>(1) with --aspell-simple option enabled.</p>
<p>This option can only be enabled for pristine aspell dictionaries created with aspell proc utility, like those avaivalable from the aspell home page, otherwise this option will make program fail.</p>
<p>It is mostly intended for use from debhelper sequence aspell_simple.pm. A simple debian/rules file for those dictionaries might then look like</p>

<pre> # ===== 8&lt; =====
 #!/usr/bin/make -f
 %:
         dh $@ --with aspell-simple
 # this is not a GNU autoconf/automake build system
 override_dh_auto_configure:
         ./configure
 # ===== &gt;8 =====
</pre>
