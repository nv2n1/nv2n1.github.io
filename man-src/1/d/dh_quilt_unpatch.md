---
title: "dh_quilt_unpatch(1)"
name: "dh_quilt_unpatch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_quilt_unpatch/"
description: "dh_quilt_unpatch – unapply patches listed in debian/patches/series"
---

<p>dh_quilt_unpatch – unapply patches listed in debian/patches/series</p> <h2>SYNOPSIS</h2>
<pre><code>dh_quilt_unpatch [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_quilt_unpatch simply calls <b>quilt pop -a</b> after having set the environment variable <b>QUILT_PATCHES</b> to <b>debian/patches</b>. All patches listed in <b>debian/patches/series</b> are then unapplied in the current directory. The command does not fail if the patches have already been unapplied.</p>
<p>If the file <b>debian/patches/series</b> does not exist or is empty, dh_quilt_unpatch returns without doing anything.</p>
<p>You can use another directory instead of <b>debian/patches</b> by setting (and exporting) the environment variable <b>QUILT_PATCH_DIR</b>.</p> <h2>EXAMPLES</h2>
<p>dh_quilt_unpatch is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh $@ --with quilt
</pre>
<p>It can also be direcly called in the clean rule.</p>

<pre>        clean:
                dh_testdir
                dh_testroot
                [ ! -f Makefile ] || $(MAKE) clean
                dh_quilt_unpatch
                dh_clean
</pre> <h2>NOTES</h2>
<p>This tool is useless if you use the source package format <b>3.0 (quilt)</b>. Consider switching to this source format if you haven't done it yet.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1).</p>
<p>This program is meant to be used together with debhelper.</p> <h2>AUTHOR</h2>
<p>Raphael Hertzog &lt;hertzog@debian.org&gt;</p>
