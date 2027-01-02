---
title: "jh_linkjars(1)"
name: "jh_linkjars"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_linkjars/"
description: "jh_linkjars – populate folders with symlinks to jar files"
---

<p>jh_linkjars – populate folders with symlinks to jar files</p> <h2>SYNOPSIS</h2>
<p>jh_linkjars [debhelper options]</p><p>jh_linkjars [debhelper options] directory</p><h2>DESCRIPTION</h2>
<p>If upstream ship convenience copies of third-party jar files which have been removed (see <b>jh_repack</b>(1)), but the build system refers to that directory, <b>jh_linkjars</b> can be used to populate the directory with symlinks to the packaged jars in /usr/share/java.</p>
<p>It is called either with a directory on the command line or by specifying one target directory per line in the file debian/linkjars.</p>
<p><b>jh_linkjars</b> will scan all of the (installed) build-dependencies and create a symlink to every jar which is installed by those packages in the target directory.</p>
<p><b>jh_linkjars</b> can be called with -u to remove all the symlinks in the clean target. This is done automatically by <b>jh_clean</b>(1).</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/linkjars</i></dt> 
<dd>List of directories to populate; one directory per line.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--transitive</b></dt> 
<dd>Transitively link jar files (i.e. also include indirect dependencies in the target directory).</dd> 
<dt><b>-u</b>, <b>--unlink</b></dt> 
<dd>Remove all files/links in the target directories that <b>jh_linkjars</b> created (or would have created).</dd>
</dl>
<p>Beyond the above, <b>jh_linkjars</b> also accepts the shared debhelper options documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
