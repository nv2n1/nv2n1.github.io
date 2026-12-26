---

title: "dh_installemacsen(1)"
name: "dh_installemacsen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installemacsen/"
description: "dh_installemacsen – register an Emacs add on package"
---

<p>dh_installemacsen – register an Emacs add on package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installemacsen [debhelper options] [-n] [--priority=n] [--flavor=foo]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installemacsen</b> is a debhelper program that is responsible for installing files used by the Debian <b>emacsen-common</b> package into package build directories.</p>
<p>It also automatically generates the <i>preinst</i> <i>postinst</i> and <i>prerm</i> commands needed to register a package as an Emacs add on package. The commands are added to the maintainer scripts by <b>dh_installdeb</b>. See <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1) for an explanation of how this works.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.emacsen-compat</dt> 
<dd>Installed into <i>usr/lib/emacsen-common/packages/compat/package</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.emacsen-install</dt> 
<dd>Installed into <i>usr/lib/emacsen-common/packages/install/package</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.emacsen-remove</dt> 
<dd>Installed into <i>usr/lib/emacsen-common/packages/remove/package</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.emacsen-startup</dt> 
<dd>Installed into etc/emacs/site-start.d/50<i>package</i>.el in the package build directory. Use <b>--priority</b> to use a different priority than 50.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>prerm</i> scripts.</dd> 
<dt><b>--priority=</b><i>n</i></dt> 
<dd>Sets the priority number of a <i>site-start.d</i> file. Default is 50.</dd> 
<dt><b>--flavor=</b><i>foo</i></dt> 
<dd>Sets the flavor a <i>site-start.d</i> file will be installed in. Default is <b>emacs</b>, alternatives include <b>xemacs</b> and <b>emacs20</b>.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command. Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) &quot;usr/share/doc/emacsen-common/debian-emacs-policy.gz&quot;</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
