---

title: "dh_installlogrotate(1)"
name: "dh_installlogrotate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installlogrotate/"
description: "dh_installlogrotate – install logrotate config files"
---

<p>dh_installlogrotate – install logrotate config files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installlogrotate [debhelper options] [--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installlogrotate</b> is a debhelper program that is responsible for installing logrotate config files into <i>etc/logrotate.d</i> in package build directories. Files named <i>debian/package.logrotate</i> are installed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Look for files named <i>debian/package.name.logrotate</i> and install them as <i>etc/logrotate.d/name</i>, instead of using the usual files and installing them as the package name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
