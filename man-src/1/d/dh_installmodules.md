---

title: "dh_installmodules(1)"
name: "dh_installmodules"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installmodules/"
description: "dh_installmodules – register kernel modules"
---

<p>dh_installmodules – register kernel modules</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installmodules [debhelper options] [-n] [--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installmodules</b> is a debhelper program that is responsible for registering kernel modules.</p>
<p>Kernel modules are searched for in the package build directory and if found, <i>preinst</i>, <i>postinst</i> and <i>postrm</i> commands are automatically generated to run <b>depmod</b> and register the modules when the package is installed. These commands are inserted into the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.modprobe</dt> 
<dd>Installed to usr/lib/modprobe.d/<i>package</i>.conf in the package build directory. Before compat version 14, files get installed under etc/modprobe.d instead.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>preinst</i>/<i>postinst</i>/<i>postrm</i> scripts.</dd> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>When this parameter is used, <b>dh_installmodules</b> looks for and installs files named debian/<i>package</i>.<i>name</i>.modprobe instead of the usual debian/<i>package</i>.modprobe</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
