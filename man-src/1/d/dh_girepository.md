---
title: "dh_girepository(1)"
name: "dh_girepository"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_girepository/"
description: "dh_girepository – compute dependencies for GObject introspection packages"
---

<p>dh_girepository – compute dependencies for GObject introspection packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_girepository [debhelper options] [-ldirectory] [-pdirectory] [-Xitem] [private [...]]</code></pre><h2>DESCRIPTION</h2>
<p>dh_girepository is a debhelper program to compute dependencies for packages shipping GObject introspection data.</p>
<p>The dependencies are generated in the ${gir:Depends} substitution variable.</p>
<p>The minimal version of the generated dependencies is calculated by looking first at the version of the packages declared in the build-dependencies of the building package. If a package is not declared in the build-dependencies, the minimal version of that package is calculated by looking at the version of the package containing the corresponding .gir file defined in the build-dependencies.</p>
<p>Note that dh_girepository will not be executed automatically by dh; you need to use &quot;dh $@ --with gir&quot; for &quot;dh&quot; to include it.</p> <h2>OPTIONS</h2>
<p>Note that the <b>-p</b> option conflicts with the <b>-p</b> option defined by <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) (see Debian bug #703941 &lt;https://bugs.debian.org/703941&gt;). To run <b>dh_girepository</b> on a single package, use &quot;dh_girepository --package=gir1.2-foo-1.0&quot; instead of the usual <b>-p</b>.</p>
<dl> 
<dt><b>-l</b><i>directory</i></dt> 
<dd>Specify a directory (or a colon-separated list of directories) where to look for the .gir XML files that were used to generate the .typelib files that are scanned. This option is only necessary if those files are not shipped in another, architecture-dependent package.</dd> 
<dt><b>-p</b><i>directory</i></dt> 
<dd>Specify a directory (or a colon-separated list of directories) where to look for the dependencies. This is useful when a dependency ships the .typelib in a private directory.</dd> 
<dt><b>-X</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being analyzed.</dd> 
<dt><i>private [...]</i> List of directories where to look for typelibs and the corresponding .gir files. Useful when the package installs its typelibs in a private directory, such as /usr/lib/&lt;package&gt;. Library dependencies are also looked there, in case your typelib depends on a library that you ship on a private directory.</dt> 

</dl> <h2>CONFORMS TO</h2>
<p>GObject introspection mini policy as of 2011-03-30.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of gobject-introspection but is made to work with debhelper.</p> <h2>AUTHOR</h2>
<p>Josselin Mouette &lt;joss@debian.org&gt;</p>
