---

title: "dh_builddeb(1)"
name: "dh_builddeb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_builddeb/"
description: "dh_builddeb – build Debian binary packages"
---

<p>dh_builddeb – build Debian binary packages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_builddeb [debhelper options] [--destdir=directory] [--filename=name] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_builddeb</b> simply calls <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1) to build a Debian package or packages. It will also build dbgsym packages when <b><a href="/docs/linux/man/1-dh_strip/">dh_strip</a></b>(1) and <b><a href="/docs/linux/man/1-dh_gencontrol/">dh_gencontrol</a></b>(1) have prepared them.</p>
<p>It supports building multiple binary packages in parallel, when enabled by DEB_BUILD_OPTIONS.</p>
<p>When the <i>Rules-Requires-Root</i> field is not (effectively) <i>binary-targets</i>, <b>dh_builddeb</b> will pass <b>--root-owner-group</b> to <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--destdir=</b><i>directory</i></dt> 
<dd>Use this if you want the generated <i>.deb</i> files to be put in a directory other than the default of &quot;<i>..</i>&quot;.</dd> 
<dt><b>--filename=</b><i>name</i></dt> 
<dd>Use this if you want to force the generated .deb file to have a particular file name. Does not work well if more than one .deb is generated!</dd> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1) when it is used to build the package.</dd> 
<dt><b>-u</b><i>params</i></dt> 
<dd>This is another way to pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1). It is deprecated; use <b>--</b> instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
