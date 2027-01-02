---
title: "dh_dlopenlibdeps(1)"
name: "dh_dlopenlibdeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_dlopenlibdeps/"
description: "dh_dlopenlibdeps – parse dlopen library dependencies from ELF notes"
---

<p>dh_dlopenlibdeps – parse dlopen library dependencies from ELF notes</p> <h2>SYNOPSIS</h2>
<pre><code>dh_dlopenlibdeps [debhelper options] [-Xitem]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_dlopenlibdeps</b> is a debhelper program that is responsible for calculating dlopen library dependencies for packages.</p>
<p>This program follows the dlopen notes metadata specification as defined at https://systemd.io/ELF_DLOPEN_METADATA/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being parsed. This will make their dependencies be ignored. This may be useful in some situations, but use it with caution. This option may be used more than once to exclude more than one thing.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>dh_shlibsdeps</b>(1)</p> <h2>AUTHOR</h2>
<p>Luca Boccassi &lt;bluca@debian.org&gt;</p>
