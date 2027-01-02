---
title: "dh-dist-zilla(7)"
name: "dh-dist-zilla"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dh-dist-zilla/"
description: "dh-dist-zilla – debhelper add-on to run dzil (Dist::Zilla) during build"
---

<p>dh-dist-zilla – debhelper add-on to run dzil (Dist::Zilla) during build</p> <h2>DESCRIPTION</h2>
<p>The dh-dist-zilla package provides a sequence addon for debhelper 7 and above which can be used in the following two ways:</p>
<p>In &quot;debian/rules&quot; since debhelper 7:</p>

<pre>    #!/usr/bin/make -f
    export DH_VERBOSE=1
    %:
        dh $@ --with dist-zilla
</pre>
<p>Since debhelper 11.4 alternatively also just in &quot;debian/control&quot;:</p>

<pre>    Build-Depends: dh-sequence-dist-zilla
</pre>
<p>Both variants will call &quot;dzil build&quot; prior to &quot;dh_auto_configure&quot;, &quot;dzil clean&quot; before &quot;dh_clean&quot; and will add the option &quot;-D <i>build-directory</i>&quot; to &quot;dh_auto_configure&quot;, &quot;dh_auto_build&quot;, &quot;dh_auto_install&quot;, and &quot;dh_auto_test&quot;.</p> <h3>How to generate the .orig.tar.xz &quot;upstream&quot; tar-ball</h3>
<p>A `debian/rules` file as mentioned above also provides a `get-orig-source` target to generate a source tar ball which contains the minimal necessary contents (compared to the contents of tar-ball for CPAN which would require some additional, generated meta data files):</p>

<pre>    make -f debian/rules get-orig-source
</pre>
<p>Or if your `debian/rules` file is executable, you can also just call it like this:</p>

<pre>    debian/rules get-orig-source
</pre>
<p>If you want to type even less, there's also a `origtar` alias (named after the `origtargz` script from the `devscripts` package) for this target:</p>

<pre>    debian/rules origtar
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dzil</b>(1), <b>dh_dzil_build</b>(1), <b>dh_dzil_clean</b>(1), <b>dh_dist_zilla_origtar</b>(1)</p> <h2>AUTHOR</h2>
<p>Elmar Heeb &lt;elmar@heebs.ch&gt; and Axel Beckert &lt;abe@debian.org&gt;</p>
