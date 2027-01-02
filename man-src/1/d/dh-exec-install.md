---
title: "dh-exec-install(1)"
name: "dh-exec-install"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-exec-install/"
description: "dh-exec-install – Install (and possibly rename) files."
---

<p>dh-exec-install – Install (and possibly rename) files.</p> <h2>SYNOPSIS</h2>
<pre><code>#! /usr/bin/dh-exec
debian/default.conf =&gt; /etc/my-package/start.conf
=&gt; /usr/bin/runme
usr/bin/*
[linux-any kfreebsd-any] some-arch-specific-file /usr/lib/foo/</code></pre><h2>DESCRIPTION</h2>
<p>Being a sub-command of <b>dh-exec</b>(1), this program must not be ran directly, but through <b>dh-exec</b>, which automatically runs all available sub-commands if run bare; or explicitly with <b>dh-exec --with=install</b>.</p>
<p>It is meant to be used for the <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1) family of files, and those alone. If it finds that its input is not such a file, it will do nothing, but echo back the contents. For a full list of recognised files, see the <b>FILE TYPES</b> section of this manual.</p>
<p>The purpose of the program is to extend <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1)'s functionality, by allowing to specify a destination filename, and a way to move (instead of copy) a file to a single package.</p>
<p>The first can be accomplished by a special syntax: the <i>&quot; =&gt; &quot;</i> mark between a source and a destination means that the source file should be installed with the specified destination name.</p>
<p>For obvious reasons, the source <b>must not</b> be a wildcard, and the destination in this case <b>must</b> be a file, and not a directory.</p>
<p>The second extension follows a simpler syntax: any filename prefixed with <i>&quot;=&gt;&quot;</i> will be moved instead of copied to the package. This allows one to move a file out of a directory to a package, and install the rest of the files in the same dir into another package.</p>
<p>See the <b>FILTERING</b> section of <b>dh-exec</b>(1) for more information about how lines are filtered. Any non-comment lines without a filter will be left alone.</p>
 <h2>RESTRICTIONS</h2>
<p>Due to the way executable scripts are called from <b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), there is no way to know what options were used for the original <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1). This means, that the <b>--sourcedir</b> option of <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1) will not work correctly when <b>dh-exec-install</b> is in use.</p>
 <h2>FILE TYPES</h2>
<p>The program supports <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1) and <b><a href="/docs/linux/man/1-dh_installmanpages/">dh_installmanpages</a></b>(1) files only.</p>
 <h2>IMPLEMENTATION</h2>
<p>Internally, the renaming happens by creating a temporary directory under <i>debian/tmp/</i>, and copying (or moving, if the source was under <i>debian/tmp/</i> to begin with) the file there, with the new name.</p>
<p>This is done this way to allow <i><a href="/docs/linux/man/1-dh_install/">dh_install</a></i>(1) to do the real copying, and allow its options to continue working, even when renaming is involved.</p>
<p>The temporary directory is put under <i>debian/tmp</i> so that it will be cleaned by <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) when the <b>clean</b> target gets to run. Thus, no extra code is needed anywhere to clean up the renamed files.</p>
 <h2>ENVIRONMENT</h2>
<p><i>DH_EXEC_SCRIPTDIR</i></p>
<p>Indicates which directory the command-specific scripts should be sought for. If not specified, scripts will be searched for in <i>/usr/share/dh-exec/</i>.</p>
 <h2>FILES</h2>
<p><i>$DH_EXEC_SCRIPTDIR/dh-exec-install-*</i></p>
<p>The various scripts for the higher-level program.</p>
 <h2>VERSIONS</h2>
<p>The sub-command was introduced in dh-exec version <i>0.1</i>. Support for <b><a href="/docs/linux/man/1-dh_installmanpages/">dh_installmanpages</a></b>(1) files were added in version <i>0.13</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b>dh-exec</b>(1), <b><a href="/docs/linux/man/1-dh_install/">dh_install</a></b>(1), <b><a href="/docs/linux/man/1-dh_installmanpages/">dh_installmanpages</a></b>(1), <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
