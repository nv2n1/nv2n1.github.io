---
title: "jh_generateorbitdir(1)"
name: "jh_generateorbitdir"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jh_generateorbitdir/"
description: "jh_generateorbitdir – Creates and populates an orbit dir used by pde-build for third-party jar files."
---

<p>jh_generateorbitdir – Creates and populates an orbit dir used by pde-build for third-party jar files.</p> <h2>SYNOPSIS</h2>
<pre><code>jh_generateorbitdir [debhelper options] [--orbit-dir=dir] [orbit-dep [...]]</code></pre><h2>DESCRIPTION</h2>
<p>jh_generateorbitdir is a javahelper program that handles creation of an orbit dependency dir. This directory has to be populated with non-eclipse jar files. However, eclipse refers to these jars by their &quot;symbolic name&quot;. jh_generateorbitdir can extract this name from the jar's manifest (provided it has the OSGi metadata) and create a symlink to it.</p>
<p>jh_generateorbitdir will replace regular files with symlinks if they are present in the orbit dir and clash with the name of one of the orbit jars. If an orbit jar name clashes with a symlink in the orbit dir, then jh_generateorbitdir will assume that the given jar has already been symlinked correctly. In this case the jar file is still recorded in the cache (see below).</p>
<p>jh_generateorbitdir will also check the default installation for jar files on Debian systems (at the time of writing /usr/share/java), if it cannot find the jar in the current dir.</p>
<p>Jar files replaced by jh_generateorbitdir will be recorded so that jh_installeclipse can replace with symlinks them post install.</p> <h2>FILES</h2>
<dl> 
<dt>debian/eclipse.orbitdeps</dt> 
<dd>List of orbit dependencies - one per line. This can be used as an alternative to passing it per command line.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--orbit-dir=</b><i>dir</i></dt> 
<dd>Specifies the directory from where the orbit-dir is or should be created. Defaults to &quot;debian/.eclipse_build/orbitdeps&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>  jh_generateorbitdir --orbit-dir orbit asm3 oro
</pre>
<p>Will generate a folder called orbit with two symlinks based on asm3 and oro's symbolic name.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of javahelper and uses debhelper as backend. There are also tutorials in /usr/share/doc/javahelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This tool is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
