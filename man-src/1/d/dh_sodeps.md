---
title: "dh_sodeps(1)"
name: "dh_sodeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_sodeps/"
description: "dh_sodeps – generate library dependencies for development *.so symlinks"
---

<p>dh_sodeps – generate library dependencies for development *.so symlinks</p> <h2>SYNOPSIS</h2>
<pre><code>dh_sodeps [debhelper options] [-Vversioninfo]</code></pre><h2>DESCRIPTION</h2>
<p>dh_sodeps is a helper program that generates library dependencies for *.so symlinks that are typically found in the library development packages.</p>
<p>It basically looks for <i>usr/lib/*.so</i> in the package build directory, finds all local arch specific packages that actually contain targets of those symlinks and adds dependencies on the discovered packages to the &quot;so:Depends&quot; substitution variable. Dependencies are strict by default, i.e. (=${binary:Version}) if the package containing *.so is arch specific or (&gt;=${source:Version}) if it is arch independent.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b><i>versioninfo</i>, <b>--version-info</b>=<i>versioninfo</i></dt> 
<dd>Use the specified version information for dependencies. If this option is not specified, dh_sodeps will generate a strict dependency as explained above. Please note that you don't need to enclose the value in brackets. dh_sodeps will do this automatically.</dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude</b> <i>item</i></dt> 
<dd>Do not calculate dependencies for *.so files that contain &quot;item&quot; anywhere in their path/filename. You may use this option multiple times to build up a list of things to exclude.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Modestas Vainius &lt;modax@debian.org&gt;</p>
