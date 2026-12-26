---

title: "dh_shlibdeps(1)"
name: "dh_shlibdeps"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_shlibdeps/"
description: "dh_shlibdeps – calculate shared library dependencies"
---

<p>dh_shlibdeps – calculate shared library dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dh_shlibdeps [debhelper options] [-Lpackage] [-ldirectory] [-Xitem] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_shlibdeps</b> is a debhelper program that is responsible for calculating shared library dependencies for packages.</p>
<p>This program is merely a wrapper around <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1) that calls it once for each package listed in the <i>control</i> file, passing it a list of ELF executables and shared libraries it has found.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being passed to <b>dpkg-shlibdeps</b>. This will make their dependencies be ignored. This may be useful in some situations, but use it with caution. This option may be used more than once to exclude more than one thing.</dd> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1).</dd> 
<dt><b>-u</b><i>params</i>, <b>--dpkg-shlibdeps-params=</b><i>params</i></dt> 
<dd>This is another way to pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1). It is deprecated; use <b>--</b> instead.</dd> 
<dt><b>-l</b><i>directory</i>[<b>:</b><i>directory</i> ...]</dt> 
<dd>With recent versions of <b>dpkg-shlibdeps</b>, this option is generally not needed. <p>It tells <b>dpkg-shlibdeps</b> (via its <b>-l</b> parameter), to look for private package libraries in the specified directory (or directories -- separate with colons). With recent versions of <b>dpkg-shlibdeps</b>, this is mostly only useful for packages that build multiple flavors of the same library, or other situations where the library is installed into a directory not on the regular library search path.</p> </dd> 
<dt><b>-L</b><i>package</i>, <b>--libpackage=</b><i>package</i></dt> 
<dd>With recent versions of <b>dpkg-shlibdeps</b>, this option is generally not needed, unless your package builds multiple flavors of the same library or is relying on <i>debian/shlibs.local</i> for an internal library. <p>It tells <b>dpkg-shlibdeps</b> (via its <b>-S</b> parameter) to look first in the package build directory for the specified package, when searching for libraries, symbol files, and shlibs files.</p> <p>If needed, this can be passed multiple times with different package names.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose that your source package produces libfoo1, libfoo-dev, and libfoo-bin binary packages. libfoo-bin links against libfoo1, and should depend on it. In your rules file, first run <b>dh_makeshlibs</b>, then <b>dh_shlibdeps</b>:</p>

<pre>        dh_makeshlibs
        dh_shlibdeps
</pre>
<p>This will have the effect of generating automatically a shlibs file for libfoo1, and using that file and the libfoo1 library in the <i>debian/libfoo1/usr/lib</i> directory to calculate shared library dependency information.</p>
<p>If a libbar1 package is also produced, that is an alternate build of libfoo, and is installed into <i>/usr/lib/bar/</i>, you can make libfoo-bin depend on libbar1 as follows:</p>

<pre>        dh_shlibdeps -Llibbar1 -l/usr/lib/bar
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dpkg-shlibdeps/">dpkg-shlibdeps</a></b>(1)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
