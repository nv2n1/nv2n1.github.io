---
title: "zmk.Symlink(5)"
name: "zmk-symlink"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-symlink/"
description: "Symlink – template for creating symbolic links"
---

<p><code>Symlink</code> – template for creating symbolic links</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# "link" is any valid identifier.
link.SymlinkTarget = target
$(eval $(call ZMK.Expand,Symlink,link))</code></pre><h2>DESCRIPTION</h2>
<p>The template <code>Symlink</code> once <i>expanded</i> with a <i>link name</i> to creates rules for creating, removing, installing and removing a single symbolic link to a given target file.</p>
<p>This template behaves like the Program template, in that it creates the symbolic link both locally, during development as well as when the project is installed.</p> <h2>TARGETS</h2>
<p>This module provides the following targets.</p> <h3>$(link)</h3>
<p>This target represents the symbolic link</p> <h3>all</h3>
<p>This <i>phony</i> target depends on <i>$(link)</i></p> <h3>clean</h3>
<p>This <i>phony</i> target removes <i>$(link)</i></p> <h3>install</h3>
<p>This target creates the symbolic link <i>$(link)</i> in <i>$(link.InstallDir)</i>, with the name <i>$(link.InstallName)</i> The target directory is automatically created if required.</p> <h3>uninstall</h3>
<p>This <i>phony</i> target removes <i>$(link)</i> as installed by the <i>install</i> target.</p> <h2>VARIABLES</h2>
<p>This module provides the following variables.</p> <h3>$(link).SymlinkTarget</h3>
<p>The target of the symbolic link.</p>
<p>There is no default value. This variable must be set before <i>expanding</i> the template.</p> <h3>$(programName).InstallDir</h3>
<p>The directory <i>$(link)</i> is installed to.</p>
<p>There is no default value. This variable must be set before <i>expanding</i> the template. To avoid installation set the install directory to the special value <i>noinst</i>.</p> <h3>$(link).InstallName</h3>
<p>The name of the program after installation.</p>
<p>The default value is <i>$(link)</i> with the directory part removed.</p> <h3>DESTDIR</h3>
<p>Path added to all installation targets.</p>
<p>This variable is normally set externally, to install a compiled program into a staging area during construction of a compiled binary package.</p> <h2>BUGS</h2>
<p>Prior to version 0.5.1, the <i>install</i> target misbehaved when <i>$(link)</i> contains a non-empty directory prefix. Incorrectly, the same prefix is replicated, somewhat confusingly in the installed symlink.</p>
<p>Consider this example:</p> <pre>include z.mk
subdir/link.SymlinkTarget = target
subdir/link.InstallDir = $(bindir)
$(eval $(call ZMK.Expand,Symlink,subdir/link))</pre><p>Running <i>make install</i> on the following example would create the symbolic link <i>$(bindir)/subdir/link -&gt; target,</i> which was unexpected.</p><p>This bug was given the identifier <i>zmk-issue-80</i>.</p> <h2>HISTORY</h2>
<p>The <code>Symlink</code> template first appeared in zmk 0.1</p> <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
