---

title: "dh_installmenu(1)"
name: "dh_installmenu"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installmenu/"
description: "dh_installmenu – install Debian menu files into package build directories"
---

<p>dh_installmenu – install Debian menu files into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installmenu [debhelper options] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installmenu</b> is a debhelper program that is responsible for installing files used by the Debian <b>menu</b> package into package build directories.</p>
<p>It also automatically generates the <i>postinst</i> and <i>postrm</i> commands needed to interface with the Debian <b>menu</b> package. These commands are inserted into the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.menu</dt> 
<dd>Debian menu files, installed into usr/share/menu/<i>package</i> in the package build directory. See <b>menufile</b>(5) for its format.</dd> 
<dt>debian/<i>package</i>.menu-method</dt> 
<dd>Debian menu method files, installed into etc/menu-methods/<i>package</i> in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i> scripts.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) <b>update-menus</b>(1) <b>menufile</b>(5)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
